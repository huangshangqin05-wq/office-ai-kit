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

## 技能目录中的第三方内容（`skills/`）

以下技能为第三方开源项目的副本（或其子集），各自保留原许可，许可全文见对应目录里的 LICENSE 文件：

| 技能 | 上游 | 许可证 | 位置 | 本仓库所做改动 |
|---|---|---|---|---|
| tarot-skill（© 2026 tarot-skill contributors） | https://github.com/daman-ovo-0404/tarot-skill | MIT | `skills/fortune/tarot-skill/LICENSE` | SKILL.md / README.md 开头加娱乐声明；脚本路径改为相对路径；未收录 tests、coverage |
| a-stock-data（simonlin1212） | https://github.com/simonlin1212/a-stock-data | Apache-2.0 | `skills/stock-picking/skills/a-stock-data/LICENSE` | 精简路由版 SKILL.md；加免责声明；路径改相对；个别示例公司名改为通用说法 |
| ashare-news-fetcher（© 2025 daymade） | https://github.com/daymade/claude-code-skills | MIT | `skills/stock-picking/skills/ashare-news-fetcher/LICENSE` | 加免责声明；去掉 .gitignore |
| stockaskill（axjing） | https://github.com/axjing/stockaskill | Apache-2.0 | `skills/stock-picking/skills/stockaskill/LICENSE` | 加免责声明；个别示例公司名改为通用说法；未收录 AGENTS.md |
| polyoddwatcher 的尖峰判断原理（© 2026 Sgdva） | — | MIT | `skills/stock-picking/skills/polymarket-anomaly/LICENSE-polyoddwatcher-MIT.txt` | 精简改写为无界面文字输出版 |

**未收录（许可不兼容）**：梅花易数技能 [muyen/meihua-yishu](https://github.com/muyen/meihua-yishu)，许可 CC BY-NC-SA 4.0（非商业、相同方式共享），与本仓库 MIT 不兼容，仅在 README 中给出上游链接。

## 照片风格技能（`skills/photo-style/`）

这些提示词由本仓库作者整理、改写，随本仓库 MIT 许可发布。其中：
- 双联海报一组的风格灵感来自公开的提示词帖示例图（原帖只有图片、没有提示词原文），提示词为本仓库作者看图后自行反推重写，不是原帖内容。
- 「光之诗意」的灵感来自网上流传的英文提示词，本目录是改写的中文融合加强版。
- `grok/` 的规格原文为韩文，来源不明；如权利人认为不宜公开，可从本仓库移除。
