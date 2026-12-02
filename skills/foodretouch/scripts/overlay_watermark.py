#!/usr/bin/env python3
"""Composite a supplied transparent PNG onto a finished menu photo."""

import argparse
import io
from pathlib import Path

from PIL import Image, ImageOps

POSITIONS = (
    "top-left", "top-center", "top-right",
    "center-left", "center", "center-right",
    "bottom-left", "bottom-center", "bottom-right",
)
FORMATS = {".jpg": "JPEG", ".jpeg": "JPEG", ".png": "PNG"}


def load_watermark(path):
    with Image.open(path) as source:
        if source.format != "PNG" or source.n_frames != 1:
            raise ValueError("The watermark must be a single-frame PNG.")
        mark = source.convert("RGBA")
    alpha = mark.getchannel("A")
    bounds = alpha.getbbox()
    if bounds is None or alpha.getextrema()[0] == 255:
        raise ValueError("The PNG must contain both visible artwork and transparency.")
    return mark.crop(bounds)


def anchor_position(anchor, available_x, available_y, margin):
    vertical, horizontal = anchor.split("-") if anchor != "center" else ("center", "center")
    if (horizontal != "center" and available_x < margin) or (
        vertical != "center" and available_y < margin
    ):
        raise ValueError("The watermark size leaves insufficient room for the requested margin.")
    x = {"left": margin, "center": available_x // 2, "right": available_x - margin}
    y = {"top": margin, "center": available_y // 2, "bottom": available_y - margin}
    return x[horizontal], y[vertical]


def save_photo(photo, path, file_format, color_profile):
    options = {"icc_profile": color_profile} if color_profile else {}
    if file_format == "JPEG":
        background = Image.new("RGBA", photo.size, "white")
        photo = Image.alpha_composite(background, photo).convert("RGB")
        options.update(quality=96, subsampling=0)

    # Encode before opening the destination. Exclusive creation works on exFAT.
    encoded = io.BytesIO()
    photo.save(encoded, format=file_format, **options)
    with path.open("xb") as stream:
        try:
            stream.write(encoded.getbuffer())
            stream.flush()
        except OSError:
            stream.close()
            path.unlink()
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("photo", type=Path, help="finished menu photo")
    parser.add_argument("watermark", type=Path, help="supplied transparent PNG")
    parser.add_argument("output", type=Path, help="new JPG or PNG output")
    placements = parser.add_mutually_exclusive_group()
    placements.add_argument("--position", choices=POSITIONS)
    placements.add_argument("--xy", type=int, nargs=2, metavar=("X", "Y"))
    parser.add_argument("--width", type=int, help="visible watermark width in output pixels")
    parser.add_argument("--margin", type=int, help="inset from the anchored edge in pixels")
    args = parser.parse_args()

    file_format = FORMATS.get(args.output.suffix.lower())
    if not file_format:
        parser.error("Output must end in .jpg, .jpeg or .png.")
    if args.width is not None and args.width < 1:
        parser.error("--width must be positive.")
    if args.margin is not None and (args.margin < 0 or args.xy is not None):
        parser.error("--margin must be non-negative and can only be used with anchored positions.")

    try:
        with Image.open(args.photo) as source:
            profile = source.info.get("icc_profile") if source.mode in ("RGB", "RGBA") else None
            photo = ImageOps.exif_transpose(source).convert("RGBA")
        mark = load_watermark(args.watermark)
        if args.width is None:
            mark.thumbnail(
                (max(1, round(photo.width * 0.12)), max(1, round(photo.height * 0.16))),
                Image.Resampling.LANCZOS,
            )
        else:
            height = max(1, round(args.width * mark.height / mark.width))
            if args.width > photo.width or height > photo.height:
                raise ValueError("The requested watermark size exceeds the photo.")
            mark = mark.resize((args.width, height), Image.Resampling.LANCZOS)

        available_x = photo.width - mark.width
        available_y = photo.height - mark.height
        margin = args.margin if args.margin is not None else round(min(photo.size) * 0.03)
        x, y = args.xy if args.xy is not None else anchor_position(
            args.position or "bottom-right", available_x, available_y, margin
        )
        if not (0 <= x <= available_x and 0 <= y <= available_y):
            raise ValueError("The watermark would extend beyond the photo.")
        photo.alpha_composite(mark, dest=(x, y))
        save_photo(photo, args.output, file_format, profile)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
