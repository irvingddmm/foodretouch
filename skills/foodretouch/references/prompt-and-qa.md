# 编辑提示词与复核

## 标准提示词骨架

按目标图实际内容删改，不要机械堆叠所有可选项。用过风格样图时，先按下文[样图提炼与验收](#样图提炼与验收)写出独立布景，再把重新选定的台面、后景、道具、摆位和摄影语言填入提示词。

```text
Use case: precise-object-edit
Asset type: menu-ready restaurant dish image for digital menus, printed menus, and online platforms
Primary request: Only redesign the surrounding table surface, background, environmental lighting, and framing. Make the result look like a professionally photographed high-end Cantonese restaurant menu image, not a lifestyle dining-table scene.
Input image: Image 1 is the edit target and the sole source of truth for the dish and original serving ware. External style references are analyzed before editing. Use only the written photographic cues and the newly arranged scene in the generation prompt.
Scene family: Apply the selected <main-kitchen dish OR dim sum> category and the proposed setup authorized for this batch. Follow the user’s explicit category when given. Otherwise match the category using scene-routing before proposing the setup.
Scene/backdrop: Use one clean, low-information surface in <dark stone, deep wood, muted olive, smoky green, or another low-saturation color selected for clear separation from the dish and vessel>. Keep the background restrained and softly out of focus.
Environment accents: State the table, visible background structure, and one identifiable primary photography prop with an exact side or rear placement. Compose so the prop's outline and the background layer still read at menu-thumbnail size. Apply zero to two secondary accents. Surface grain, a tiny fabric sliver, a shadow or a nondescript blotch does not satisfy the prop requirement. Choose props that fit the restaurant and dish, such as banquet textiles, restrained fresh flowers, or an identifiable restaurant fixture. Tea ware is a blurred background styling element only, not an active dining setup. Do not add chopsticks, knives, forks, spoons, wine glasses, sauce dishes, or extra dining plates. Props must never touch, surround, or compete with the dish.
Composition/framing: Landscape 4:3. Keep the full vessel visible, normally occupying about 75%–90% of the frame, with only narrow balanced background margins (usually about 4%–10% of the short edge). Place the dish at or near the center and make the food the visual anchor. Use an approximately 30–45 degree downward three-quarter view with natural foreshortening. The vessel must rest flat and firmly on the horizontal tabletop, with perspective, vanishing direction, base contact, and soft contact shadow consistent with the table. Never turn a round plate into an almost circular front-facing display plane, never tilt a long platter toward the viewer like a hanging object, and never allow a floating appearance. Preserve the exact dish, vessel, ingredient relationships, and source visual identity while correcting only the overall support-plane perspective when necessary. Unless the user explicitly requests a copy area, use a tight food-first menu crop rather than decorative empty space.
Chicken orientation: Use a real source view in which the chicken is placed across the table, with the rump toward the side or slightly away. Preserve that source viewpoint, chicken silhouette, wings, legs, skin grain, char marks, vessel and plating. If the current source requires a new viewpoint, find a matching real photo or clear video frame before editing. Never synthesize a hidden side or redraw the chicken to meet the orientation rule.
Lighting/mood: Warm diffused side-front key light with soft fill. Aim for the polished, welcoming appearance of an upscale Cantonese restaurant menu and realistic, appetizing food colors. Avoid temple-like settings, Zen-style arrangements and cold, desaturated still-life styling. Keep the food and original vessel crisp, with natural shadows and a softly blurred background. Use moderate contrast, no HDR, and no hard top light.
Reflection and cleaning: Remove harsh glare, blown white patches, reflected lamps, windows or people. Clean fingerprints, oil film, dried water spots, dust, loose crumbs and incidental drips from empty rim areas, vessel interiors, lid, handles, saucer and original utensils. Preserve the exact vessel shape, color, material, glaze texture, curvature, decoration and soft continuous contour highlights. Retain food and its intended sauce. Keep only natural soft reflections. Preserve realistic food and sauce sheen unless it is clipped or obscures texture.
Output target: landscape 4:3 at exactly 2048 x 1536 px by default; do not stretch the image. Follow a user-specified ratio or size instead when provided.
Hard invariants: Keep the exact food, ingredients, quantity, portion size, relative sizes, colors, doneness, texture, natural irregularities, plating, garnish, original serving ware, bamboo steamer, source camera perspective, scale relationships, and main composition unchanged.
Batch grouping: Before editing a multi-image batch, group similar dishes into visual families. In a 9-image batch, normally use 2–3 families; each family may share one main tabletop and base background across 3–4 images. Within a family, keep the shared tabletop and background, and give each image at least one visible change in the prop, its placement, or the textile fold/color. Pick a suitable combination that has not been used in this batch. Across different styles, change the main tabletop or background structure and vary either the main prop type or its arrangement. Match an exact setup only when it is an approved house setup. External style references always require a visibly distinct composition and prop selection.
Constraints: Change only the environment, framing, environmental lighting, unwanted vessel reflections, and approved background styling. Do not redesign, repaint, replace, enlarge, perfect, or standardize the food or original vessel. Add no new edible item. Do not add active dining utensils or extra dining plates. No text, logo, watermark, or signature. Exclude printed liners, recognizable props, signature decorative structures and brand identifiers from style references.
Avoid: white or pale background that merges with the serving ware; strict overhead flat lay; a round plate shown as a near-perfect circle facing the viewer; a platter that appears upright, tilted toward camera, hanging, or floating; inconsistent tabletop and vessel perspective; weak or missing contact shadow; excessive negative space; undersized food subject; clipped vessel; oversharpening; HDR; plastic food texture; excessive gloss; harsh vessel reflections; dramatic smoke; fake steam; artificial ingredients; crowded studio styling; obvious AI artifacts.
```

生图和重试阶段始终输出无字底图。客户上传的透明 PNG 只按[客户水印与 Logo](watermark.md)在最终尺寸确定后叠加。

如果用户指定了其他比例、尺寸或文案留白，把它加入 `Composition/framing` 并覆盖默认 4:3；如果用户指定了背景或明暗，替换默认场景，不额外添加冲突要求。“不新增餐具”和“压制器皿强反光”仍然生效，除非用户本次明确要求保留某项现有内容。

## 更窄的重试提示词

当第一次结果改变了菜品、器皿或引入餐具时，第二次只强调环境替换：

```text
Edit the environment only. Preserve every visual characteristic of the dish and all original serving ware as closely as possible. Do not regenerate, restyle, enhance, resize, move, add, remove, or perfect any food, garnish, plate, pot, or steamer. Keep the source subject perspective. Replace only the surroundings with the agreed tabletop, a visible background structure and distinguishable primary photography prop. Refine lighting. Remove harsh glare and surface dirt from the original serving ware while preserving soft material-defining highlights. Add no tableware, dining accessories, food, text, logo, watermark, or steam. Deliver a clean landscape 4:3 menu image at 2048 x 1536 px.
```

若鸡菜缺少合适的实拍角度，按「鸡菜上桌朝向」补找素材或确认是否沿用原角度。重试只修环境或器皿反光，鸡身仍取自实拍。

## 出图复核

菜品和器皿以目标原片为核对依据。外部风格样图按下文的独立验收项比较。

- 菜品种类、数量、份量、颜色、熟度和纹理是否一致；
- 每块食物的大小关系和位置是否一致，摆盘及装饰物是否被改变；
- 鸡菜保留完整鸡身轮廓时，先对照所选实拍核对轮廓、翼腿比例、鸡皮颗粒和焦痕，再从客席方向检查鸡身横置、尾端朝侧方或斜后方；用户确认沿用原角度时按已确认的构图验收；
- 原有碟子、蒸笼、锅具及其他器皿是否被替换、变形、移位或裁切；
- 类别是否与用户明确指定或本批匹配后提交的方案一致，台面、背景、主道具及光线是否符合本次确认或授权直接执行的搭配；
- 实际输出是否为默认横屏 4:3、2048×1536px，且没有拉伸；若用户指定其他尺寸，则核对用户尺寸；
- 构图是否适合本 Skill 的约 30–45°三分之四视角，且保留原主体透视；
- 盛器是否真实平放在桌面上，圆盘有没有被做成几乎正圆、正面朝观众的竖立展示面，长盘有没有像倾斜悬挂；盛器与桌面的透视、消失方向、底部接触和柔和落影是否一致，有没有悬空感；
- 主体是否居中或接近居中、完整入画，并通常占画面约 75%–90%；盘外背景边距是否克制，菜品是否为视觉锚点，有没有为了高级感缩小整盘或制造大片无用途留白；
- 是否误加正在使用的筷子、刀叉、勺子、酒杯、蘸料碟或额外餐盘；茶具、茶托、茶盘若出现，是否只作为克制虚化的摄影道具；
- 缩看每张时，能否指出实际入画的主道具及独立的后景层次。只看到桌面、抽象色块或一条认不出的布边时，修改构图和摆位后重验；
- 同批图片是否已分成少量视觉组，且相近的 3–4 张能够共用主台面和基础背景；
- 并排缩看，组内每张是否至少有一处可见的道具、摆位或布艺差异，且完整组合不重复。不同风格组之间是否同时改变了基础布景和主道具类型或摆设。若实际入画效果重复，只调整重复图的环境并复核菜品；
- 背景是否低饱和、低信息、与器皿清楚分离，并通过浅景深集中注意力；
- 光线是否为自然暖柔侧前光配轻柔补光，有无强硬顶光、死黑阴影、HDR 或过度锐化；
- 放大逐一检查盘沿、空白盘面、器皿内壁、盖、柄及原有餐具。刺眼高光、死白斑、灯具/窗户/人物倒影、指印、油膜、水渍和意外溅汁须处理干净；
- 去反光后是否仍保留器皿材质、釉面纹理、曲面和柔和轮廓高光，没有变成塑料或假哑光；
- 食物与酱汁是否保留真实轻微光泽，没有因去反光而变干、变灰或丢失纹理；
- 选用「橄榄绿自然静物」时，检查主道具是否退在菜与器皿之后，荷叶或木板的承重处是否平实，光斑是否比菜面柔和，白瓷与菜色是否保留原有色调；
- 无字底图是否干净，有无误加文字、标记、假蒸汽或明显 AI 痕迹。若客户要求添加 PNG，另查最终水印是否与源 PNG 和指定位置一致。
- 成片以可逐张打开的独立文件交付，默认 JPG。核对文件名与菜式、批量编号与上传顺序是否对应。

只有主体保留、菜单构图、无新增餐具、后景与道具可辨、器皿洁净和反光控制均通过，且按下述要求完成自检，才把结果作为完成品。

## 样图提炼与验收

1. **分析样图**。只记录主光方向与软硬度、色温与色调倾向、主台面材质的通用质感、景深与虚化层次、氛围与情绪。具体构图、摆设坐标、独特造型器物、标志性装饰结构和品牌识别符号不得写入提示词或作为风格特征入库。
2. **重组布景**。按目标菜品、原器皿和原片透视，从自有库重新选择台面、后景和道具。分别确定新的构图与道具组合，使两方面都能肉眼看出与样图的差异。无字示意同样先完成独立布景，再以文字生成。只裁切、镜像、改色或挪动原样道具不能通过这一项。
3. **逐张自检**。风格图鉴的无字示意和客户成片均要检查。用过样图时并排缩看，核对主体与道具的画面分布、后景结构以及主道具组合，确认构图与道具元素均有肉眼可辨的差异。再放大检查盘面、垫纸、器具、道具与背景，确认无样图特定文字、Logo、水印、特殊印字垫纸、标志性装饰结构和辨识度过高的原样道具。发现雷同或残留特征时重新选配并复检，合格后才发布图鉴或交付。客户另行提供并明确要求叠加的透明 PNG 按[水印规则](watermark.md)单独核对。
