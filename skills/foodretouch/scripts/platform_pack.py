#!/usr/bin/env python3
"""Prepare local restaurant platform image packs using Pillow."""

import argparse
import io
import re
from datetime import date
from pathlib import Path

from PIL import Image, ImageCms, ImageDraw, ImageFilter, ImageFont, ImageOps

BANNER_SIZES = {(1800, 600), (1500, 500)}
COVER_SIZES = {(1920, 1080), (2048, 1152)}
SQUARE_SIZE = 1500
JPEG_FORMATS = {".jpg", ".jpeg"}
SRGB = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB"))


def read_image(path):
    with Image.open(path) as original:
        image = ImageOps.exif_transpose(original)
        profile = image.info.get("icc_profile")
        if profile and image.mode == "RGB":
            return ImageCms.profileToProfile(
                image, ImageCms.ImageCmsProfile(io.BytesIO(profile)), SRGB
            )
        return image.convert("RGB")


def add_output_options(command):
    placement = command.add_mutually_exclusive_group()
    placement.add_argument("-o", "--output", type=Path, help="Explicit new output file.")
    placement.add_argument(
        "--batch", help="YYYYMMDD_名称 under the current directory’s outputs/."
    )


def resolve_output(args):
    if args.output is None:
        batch = args.batch or date.today().strftime("%Y%m%d_平台物料")
        if not re.fullmatch(r"[0-9]{8}_[^/\\:]+", batch) or batch != batch.strip() or batch.endswith("."):
            raise ValueError("批次请填写 YYYYMMDD_客户或批次名，且不含路径分隔符。")
        if args.mode == "gif":
            filename = "中通_三连轮播.gif"
        elif args.mode == "overview":
            filename = "五连图_总览.jpg"
        else:
            filename = f"入口1比1_{args.photo.stem}.jpg"
        return Path.cwd() / "outputs" / batch / filename

    return args.output.resolve()


def write_output(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        try:
            stream.write(data)
            stream.flush()
        except OSError:
            stream.close()
            path.unlink()
            raise


def jpeg_bytes(image):
    data = io.BytesIO()
    image.save(data, "JPEG", quality=96, subsampling=0, optimize=True, icc_profile=SRGB.tobytes())
    return data.getvalue()


def adaptive_palette(image, colors, detail):
    sample = image.resize((min(560, image.width), min(186, image.height)), Image.Resampling.BOX)
    palette = sample.quantize(colors=colors, method=Image.Quantize.MEDIANCUT)
    if detail < 1:
        reduced = tuple(round(axis * detail) for axis in image.size)
        sampled_image = image.resize(reduced, Image.Resampling.LANCZOS)
        indexed = sampled_image.quantize(palette=palette, dither=Image.Dither.NONE)
        return indexed.resize(image.size, Image.Resampling.NEAREST)
    return image.quantize(palette=palette, dither=Image.Dither.NONE)


def encode_gif(frames, delays, still, transition):
    indexed = [
        adaptive_palette(frame, *(still if delay > 100 else transition))
        for frame, delay in zip(frames, delays)
    ]
    data = io.BytesIO()
    indexed[0].save(
        data, "GIF", append_images=indexed[1:], save_all=True,
        duration=delays, loop=0, disposal=2, optimize=True,
    )
    return data.getvalue()


def make_gif(paths, output, hold_ms, max_bytes):
    shots = [read_image(path) for path in paths]
    if len({shot.size for shot in shots}) != 1 or shots[0].size not in BANNER_SIZES:
        raise ValueError("Use three banners of the same size: 1800×600 or 1500×500.")
    if len({shot.tobytes() for shot in shots}) != 3:
        raise ValueError("Use three visually distinct banners for the three stops.")
    frames, delays = [], []
    for index, shot in enumerate(shots):
        following = shots[(index + 1) % len(shots)]
        frames.append(shot)
        delays.append(hold_ms)
        for fraction in (0.25, 0.5, 0.75):
            frames.append(Image.blend(shot, following, fraction))
            delays.append(100)

    # Favor the three stills, which stay on screen much longer than each blend.
    # Lower palette and detail in stages while keeping the canvas and timing.
    candidates = [
        ((160, 1), (64, 0.55)),
        ((128, 1), (40, 0.36)),
        ((96, 1), (32, 0.22)),
        ((72, 1), (24, 0.20)),
        ((64, 0.85), (20, 0.14)),
        ((48, 0.70), (16, 0.12)),
        ((36, 0.55), (16, 0.10)),
        ((24, 0.36), (12, 0.08)),
        ((16, 0.18), (8, 0.05)),
        ((8, 0.07), (8, 0.05)),
    ]
    for still, transition in candidates:
        data = encode_gif(frames, delays, still, transition)
        if len(data) > max_bytes:
            continue
        with Image.open(io.BytesIO(data)) as gif:
            if gif.n_frames != len(frames):
                continue
        write_output(output, data)
        print(f"{output} | {shots[0].width}×{shots[0].height} | {len(frames)} frames | {len(data):,} bytes")
        return
    raise ValueError("Could not retain all three stops and transitions within the byte limit.")


def make_overview(paths, output):
    tile_w, tile_h = 480, 270
    inset, gap, heading = 24, 16, 40
    sheet = Image.new("RGB", (2 * inset + 5 * tile_w + 4 * gap, tile_h + heading + 2 * inset), "#171512")
    draw = ImageDraw.Draw(sheet)
    label = ImageFont.load_default(size=22)
    for index, path in enumerate(paths):
        image = read_image(path)
        if image.size not in COVER_SIZES:
            raise ValueError(f"{path.name}: use a 1920×1080 or 2048×1152 cover.")
        x = inset + index * (tile_w + gap)
        draw.text((x, inset), f"{index + 1:02d} / 05", font=label, fill="#D6BA91")
        image = image.resize((tile_w, tile_h), Image.Resampling.LANCZOS)
        sheet.paste(image, (x, inset + heading))
    write_output(output, jpeg_bytes(sheet))
    print(f"{output} | {sheet.width}×{sheet.height} | 5 covers")


def extend_edges(patch, rectangle, size):
    left, top, right, bottom = rectangle
    canvas = Image.new("RGB", (size, size))
    row = Image.new("RGB", (size, patch.height))
    row.paste(patch, (left, 0))
    if left:
        strip = patch.crop((0, 0, 1, patch.height))
        row.paste(strip.resize((left, patch.height)), (0, 0))
    if right < size:
        strip = patch.crop((patch.width - 1, 0, patch.width, patch.height))
        row.paste(strip.resize((size - right, patch.height)), (right, 0))
    canvas.paste(row, (0, top))
    if top:
        canvas.paste(row.crop((0, 0, size, 1)).resize((size, top)), (0, 0))
    if bottom < size:
        strip = row.crop((0, row.height - 1, size, row.height))
        canvas.paste(strip.resize((size, size - bottom)), (0, bottom))
    canvas = canvas.filter(ImageFilter.GaussianBlur(radius=size / 50))
    canvas.paste(patch, (left, top))
    return canvas


def make_square(path, output, subject_box, occupancy):
    image = read_image(path)
    x0, y0, x1, y1 = subject_box or (0, 0, image.width, image.height)
    if not (0 <= x0 < x1 <= image.width and 0 <= y0 < y1 <= image.height):
        raise ValueError("The subject box must fit inside the correctly oriented source image.")
    scale = SQUARE_SIZE * occupancy / 100 / max(x1 - x0, y1 - y0)
    center_x, center_y = (x0 + x1) / 2, (y0 + y1) / 2
    origin_x = SQUARE_SIZE / 2 - center_x * scale
    origin_y = SQUARE_SIZE / 2 - center_y * scale
    left, top = max(0, round(origin_x)), max(0, round(origin_y))
    right = min(SQUARE_SIZE, round(origin_x + image.width * scale))
    bottom = min(SQUARE_SIZE, round(origin_y + image.height * scale))
    crop = (
        max(0, (left - origin_x) / scale),
        max(0, (top - origin_y) / scale),
        min(image.width, (right - origin_x) / scale),
        min(image.height, (bottom - origin_y) / scale),
    )
    patch = image.resize((right - left, bottom - top), Image.Resampling.LANCZOS, box=crop)
    result = extend_edges(patch, (left, top, right, bottom), SQUARE_SIZE)
    write_output(output, jpeg_bytes(result))
    print(f"{output} | {SQUARE_SIZE}×{SQUARE_SIZE}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)

    gif = modes.add_parser("gif", help="Turn three 3:1 banners into a looping GIF.")
    gif.add_argument("banners", nargs=3, type=Path)
    add_output_options(gif)
    gif.add_argument("--hold-ms", default=1800, type=int, help="1600–2000 ms per banner, default 1800.")
    gif.add_argument("--max-mb", default=3.0, type=float, help="Decimal MB, at most 3.0.")

    overview = modes.add_parser("overview", help="Build a single review strip from five 16:9 covers.")
    overview.add_argument("covers", nargs=5, type=Path)
    add_output_options(overview)

    square = modes.add_parser("square", help="Render a safe-centered 1500×1500 entrance image.")
    square.add_argument("photo", type=Path)
    add_output_options(square)
    square.add_argument("--subject-box", nargs=4, type=int, metavar=("LEFT", "TOP", "RIGHT", "BOTTOM"),
                        help="Coordinates of the whole dish and vessel in the oriented image.")
    square.add_argument("--occupancy", type=int, default=84, help="Long side of subject box in percent, 78–88.")

    args = parser.parse_args()
    try:
        output = resolve_output(args)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    extension = output.suffix.lower()
    if args.mode == "gif":
        if extension != ".gif" or not 1600 <= args.hold_ms <= 2000 or not 0 < args.max_mb <= 3:
            parser.error("Use a .gif destination, hold 1600–2000 ms, and a positive limit up to 3 MB.")
        if args.hold_ms % 10:
            parser.error("--hold-ms must be a multiple of 10 for exact GIF timing.")
    elif extension not in JPEG_FORMATS:
        parser.error("Use a .jpg or .jpeg destination.")
    if args.mode == "square" and not 78 <= args.occupancy <= 88:
        parser.error("--occupancy must be between 78 and 88.")

    try:
        if args.mode == "gif":
            make_gif(args.banners, output, args.hold_ms, int(args.max_mb * 1_000_000))
        elif args.mode == "overview":
            make_overview(args.covers, output)
        else:
            make_square(args.photo, output, args.subject_box, args.occupancy)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
