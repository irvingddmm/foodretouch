# 实拍效果与动手示例

[查看三组原片与菜单成片对照](preview.jpg)

| 菜品 | 对比看点 |
| --- | --- |
| 砂锅龙虾 | 暖光与深木台面衬出龙虾色泽，保留完整砂锅。 |
| 浓汁鲍鱼花胶 | 收住顶灯反光和后厨杂物，保留金属盘与酱汁质感。 |
| 广式水晶潮州粉果 | 暖石台面与窗光衬出粉果薄皮和竹笼纹理。 |

可以用[2048 × 1536 的砂锅龙虾成片](menu-demo.jpg)试做方形入口图，再用[透明示例标识](demo-logo.png)试做右下角水印。仓库菜品图片仅供查看效果和试用，商业用图请使用你有权使用的素材。

在仓库根目录执行：

```bash
python3 -m pip install -r requirements.txt
mkdir -p outputs
python3 skills/foodretouch/scripts/platform_pack.py square examples/menu-demo.jpg -o outputs/square-demo.jpg
python3 skills/foodretouch/scripts/overlay_watermark.py examples/menu-demo.jpg examples/demo-logo.png outputs/watermark-demo.jpg --position bottom-right
```

用自己的菜品图时，先确认整盘都在画面里。需要让主体在方图里更大，可以用 `--subject-box LEFT TOP RIGHT BOTTOM` 标出完整器皿的像素范围，四个数字分别表示左、上、右、下边界。
