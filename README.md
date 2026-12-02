![FoodRetouch · 映物视觉餐饮菜单工作流](assets/cover.jpg)

# FoodRetouch · 餐饮菜单视觉工作流

**用实拍菜品做菜单图和店铺主图。** FoodRetouch 是一套 Codex Skill，适合餐厅自制菜单、餐饮摄影和门店运营。它先按菜品推荐布景，再处理反光、污点和背景。交付时对照原图检查食材、份量、摆盘和器皿。

[看效果](#效果展示) · [开始用](#快速开始) · [本地脚本](#本地脚本)

## 效果展示

![砂锅龙虾、浓汁鲍鱼花胶和广式水晶潮州粉果的实拍与精修对照](examples/preview.jpg)

三组案例来自近期餐饮拍摄。左侧保留现场原片，右侧展示实际菜单成片。想试用入口图和水印功能，可以跟着[示例步骤](examples/README.md)用同一张龙虾成片导出。

## 快速开始

**1. 安装 Skill**

在仓库首页点 **Code → Download ZIP** 并解压。用 Codex 打开解压后的仓库目录，在终端执行以下命令。也可以将整个 `skills/foodretouch/` 复制到已有项目的 `.agents/skills/` 下。

```bash
mkdir -p .agents/skills
cp -R skills/foodretouch .agents/skills/
```

**2. 在 Codex 中上传菜品照片**

开启新会话，选择支持图像编辑的环境。上传清晰原片，画面尽量带完整盘沿或锅柄。可以直接复制：

> 使用 `$foodretouch` 处理这张菜品照片。先给我一个菜单布景方案，保留原菜、原盘、数量和份量。确认后交付 4:3 菜单图，再做一张 1:1 入口图。

**3. 确认方案，查看成片**

推荐方案会说明台面、后景、道具和用光。可以指定[现有风格](skills/foodretouch/references/menu-style-catalog.md)，也可以给参考图让它提炼色调和光线。出片后重点对照盘沿、份量和摆盘，再决定是否扩展成其他规格。

| 要做什么 | 可以这样说 |
| --- | --- |
| 散拍照片整理成系列菜单 | 保留原盘和原有食材。相近菜式沿用同一组台面和背景，逐张变化道具摆位。 |
| 菜单照扩为店铺中通 | 以确认过的菜单图为母图，延展左右背景，做三张 1800 × 600 中通图，再合成 GIF。 |
| 加餐厅标识 | 给右下角加我上传的透明 PNG，保留比例和透明边缘。 |

## 交付规格

| 场景 | 工作流预设 | 配套能力 |
| --- | --- | --- |
| 菜单图 | 2048 × 1536 · 4:3 | 菜品修图、布景、复核 |
| 封面组 | 1920 × 1080 · 16:9 | 五张已完成封面的总览 |
| 店铺中通 | 1800 × 600 · 3:1 | 三张已完成横幅合并为 GIF，默认上限 3 MB |
| 入口主图 | 1500 × 1500 · 1:1 | 支持指定完整主体范围后居中排版 |
| 竖版海报 | 1536 × 2048 · 3:4 | 延展背景，可留文案区 |

这些是工作流预设。实际交付按对应上传位置要求调整。

## 本地脚本

需要 Python 3.9+。在仓库根目录安装 Pillow 后，可独立运行规格排版、总览、水印与 GIF。照片修图和场景延展由 Codex 的图像编辑能力完成。

```bash
python3 -m pip install -r requirements.txt
python3 skills/foodretouch/scripts/platform_pack.py square examples/menu-demo.jpg -o outputs/入口图.jpg
```

默认以整张源图为安全区。需要贴合菜品大小时，可根据[示例做法](examples/README.md)用 `--subject-box` 指定包含整个器皿的位置。

| 想了解 | 文档 |
| --- | --- |
| 安装入口与执行顺序 | [SKILL.md](skills/foodretouch/SKILL.md) |
| 台面、背景和道具怎么选 | [10 套布景参考](skills/foodretouch/references/menu-style-catalog.md) |
| 怎么核对原片与成片 | [编辑与验收](skills/foodretouch/references/prompt-and-qa.md) |
| 怎么打包店铺素材 | [平台物料](skills/foodretouch/references/platform-extensions.md) · [水印与 Logo](skills/foodretouch/references/watermark.md) |

由 **映物视觉** 整理与维护。如果这套流程帮你节省了交付时间，欢迎给仓库点个 **Star**。
