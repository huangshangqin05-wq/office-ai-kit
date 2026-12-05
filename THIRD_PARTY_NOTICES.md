# 第三方组件声明

本仓库中的单文件 HTML 工具内联或随附了以下开源组件，各自遵循其原许可证：

| 组件 | 用于 | 位置 | 许可证 |
|---|---|---|---|
| SheetJS Community Edition (xlsx) 0.20.3 | 读取 xlsx / csv | `templates/product-mix-monitor/`、`templates/four-quadrant-gen/`（内联） | Apache License 2.0 |
| SheetJS Community Edition (xlsx) 0.18.5（mini 精简版） | 导入 / 下载 xlsx 模板 | `templates/profit-simulator/vendor/`（许可全文见 `xlsx-LICENSE.txt`） | Apache License 2.0 |
| html2canvas 1.4.1（© Niklas von Hertzen） | 导出 PNG / PPT 图 | `templates/four-quadrant-gen/`（内联） | MIT License |
| Inter（数字字形子集） | 数字显示 | `templates/product-mix-monitor/`、`templates/four-quadrant-gen/`（内联） | SIL Open Font License 1.1 |
| 思源黑体 Source Han Sans（Bold，GB2312 汉字子集） | 标题与中文粗体 | `templates/four-quadrant-gen/`（内联） | SIL Open Font License 1.1 |

字体子集按 OFL 1.1 允许的方式再分发（子集化、内嵌），不单独出售。

`prompts/05-中文字体选择.md` 中提到的其他字体，本仓库**不附带字体文件**，请从各自官方渠道下载并遵守其许可。
