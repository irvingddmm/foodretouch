![FoodRetouch，砂锅龙虾精修成片与 FI-002 手绘场景融合](assets/cover.jpg)

# FoodRetouch · 餐饮菜单视觉工作流

**用实拍菜品做菜单图和店铺主图。** FoodRetouch 是一套面向桌面 Agent 的餐饮视觉工作流，适合餐厅自制菜单、餐饮摄影和门店运营。上传原片后，Agent 先推荐布景，再处理反光、污点和背景。交付时对照原片检查食材、份量、摆盘和器皿。

[看效果](#效果展示) · [选布景](#风格图鉴) · [安装和使用](#快速开始) · [本地脚本](#本地脚本)

## 效果展示

![砂锅龙虾、浓汁鲍鱼花胶和广式水晶潮州粉果的实拍与精修对照](examples/preview.jpg)

三组案例来自近期餐饮拍摄。左侧保留现场原片，右侧展示实际菜单成片。想试用入口图和水印功能，可以跟着[示例步骤](examples/README.md)用同一张龙虾成片导出。

## 风格图鉴

点开图片可看大图。把你喜欢的**风格名**写进需求，Agent 会沿用对应的台面、布景和光线，并按菜品调整道具摆位。以下是工作流的布景示意。

| 菜品布景 | 菜品布景 |
| --- | --- |
| <a href="assets/styles/s01.jpg"><img src="assets/styles/s01.jpg" width="420" alt="S01 蓝灰板岩与深木"></a><br><strong>S01 · 蓝灰板岩与深木</strong><br>红烧、烧味、浓汁热菜 | <a href="assets/styles/s02.jpg"><img src="assets/styles/s02.jpg" width="420" alt="S02 茶棕皮纹与木屏"></a><br><strong>S02 · 茶棕皮纹与木屏</strong><br>青蔬、浅色海鲜 |
| <a href="assets/styles/s03.jpg"><img src="assets/styles/s03.jpg" width="420" alt="S03 暖灰石面与竹影"></a><br><strong>S03 · 暖灰石面与竹影</strong><br>粽子、叶包点心 | <a href="assets/styles/s04.jpg"><img src="assets/styles/s04.jpg" width="420" alt="S04 浅陶土与驼色暖光"></a><br><strong>S04 · 浅陶土与驼色暖光</strong><br>金黄酥皮、烘烤点心 |
| <a href="assets/styles/s05.jpg"><img src="assets/styles/s05.jpg" width="420" alt="S05 暖灰砂岩与灰金织锦"></a><br><strong>S05 · 暖灰砂岩与灰金织锦</strong><br>深色层糕、卷点 | <a href="assets/styles/s06.jpg"><img src="assets/styles/s06.jpg" width="420" alt="S06 暖棕提花桌旗"></a><br><strong>S06 · 暖棕提花桌旗</strong><br>白瓷海鲜、浓汁热菜、葱油拌菜 |
| <a href="assets/styles/s07.jpg"><img src="assets/styles/s07.jpg" width="420" alt="S07 深茶褐点心陈列"></a><br><strong>S07 · 深茶褐点心陈列</strong><br>竹笼蒸点、酥皮点心、甜点拼盘 | <a href="assets/styles/s08.jpg"><img src="assets/styles/s08.jpg" width="420" alt="S08 暖棕原木托座"></a><br><strong>S08 · 暖棕原木托座</strong><br>单盅汤、浅碗小炒、酥炸菜、竹笼蒸饭 |
| <a href="assets/styles/s09.jpg"><img src="assets/styles/s09.jpg" width="420" alt="S09 橄榄绿荷叶与亚麻"></a><br><strong>S09 · 橄榄绿荷叶与亚麻</strong><br>红烧、浓汁菜、金汤、炖汤 | <a href="assets/styles/s10.jpg"><img src="assets/styles/s10.jpg" width="420" alt="S10 橄榄绿粗木与苔石"></a><br><strong>S10 · 橄榄绿粗木与苔石</strong><br>烧味、烤制菜、白瓷浅盘金黄菜 |

每种风格的色系、光线和搭配见[布景目录](skills/foodretouch/references/menu-style-catalog.md)。

## 快速开始

### 1. 选你的桌面 Agent

在 GitHub 首页点 **Code → Download ZIP**，解压后找到 `skills/foodretouch/`。要安装的是这个文件夹，里面有 `SKILL.md`、参考文档和本地脚本。

| 桌面环境 | 放在哪里 | 怎么启用 |
| --- | --- | --- |
| Claude Code | 工作目录的 `.claude/skills/foodretouch/` | 打开该项目，输入 `/foodretouch` 或在对话里指定。 |
| Claude Desktop · Cowork | 将 `foodretouch/` 文件夹打包为 ZIP，上传到 **Customize → Skills** | 启用后新开 Cowork 会话，上传照片并指定 FoodRetouch。 |
| Codex | 工作目录的 `.agents/skills/foodretouch/` | 新开该项目的会话，在技能列表选 FoodRetouch，或输入 `$foodretouch`。 |
| Google Antigravity | 工作目录的 `.agents/skills/foodretouch/` | 打开该工作区，输入 `/foodretouch` 或在对话里指定。 |
| 其他桌面 Agent | 按客户端说明安装兼容 `SKILL.md` 的技能目录 | 如果客户端支持读取本地文件，也可以在会话里请它读取 `skills/foodretouch/SKILL.md` 并按其中流程执行。 |

[Claude Code 安装说明](https://code.claude.com/docs/en/skills) · [Claude Cowork 安装说明](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Codex 安装说明](https://learn.chatgpt.com/docs/build-skills) · [Google Antigravity 安装说明](https://antigravity.google/docs/skills)

### 2. 上传菜品照片并说明用途

原片尽量拍到完整盘沿或锅柄。上传后可以直接复制这段话：

> 请用 FoodRetouch 处理这张菜品照片。这是一道大菜，用于电子菜单。先推荐布景，保留原菜、原盘、数量和份量。方案确认后出一张 4:3 菜单图，再做一张 1:1 入口图。

### 3. 确认布景，核对成片

推荐方案会说明台面、后景、道具和用光。你也可以直接指定「暖棕提花桌旗」，或上传参考图，让 Agent 提炼色调和光线。出片后对照原片检查盘沿、份量和摆盘，再决定是否出其他规格。

修图和背景延展需要当前会话具备**编辑上传图片**的工具。暂时没有该能力时，Agent 可以先给出布景方案和可在图像编辑工具中执行的说明。已验收的成片还可以单独用 Python 脚本排版、加标识或做轮播。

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

需要 Python 3.9+。在仓库根目录安装 Pillow 后，可独立运行规格排版、总览、水印与 GIF。如需处理原片或延展场景，使用当前桌面 Agent 已接入的图像编辑工具。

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
