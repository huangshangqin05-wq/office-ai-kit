# 选股方法与取数技能（学习研究用）

> **仅供学习研究，不构成投资建议，股市有风险。**
> 这里的所有规则、格式、提示词和技能，只用于学习如何**整理和核对**行情与资讯，不推荐任何具体股票，也不保证任何收益。投资决策请自行判断并自担风险。

## 内容

### `weekly-pick/` 「进攻型周选」方法（本仓库作者自写，随仓库 MIT）
每个交易日早上推送一条固定格式的消息：每周固定 5 只（3 只热点短线 + 1 只主线龙头 + 1 只事件观察），每只必须写逻辑、失效条件、关键位，价格必须用行情接口核对，查不到写「暂无」。
- `01-选股策略.md`：搭配、排除规则、每天流程
- `02-推送设置与格式.md`：推送时间与正文格式（示例里的股票和数字都是占位）
- `03-助手提示词.txt`：整段复制给你的 AI 助手
- `04-数据源速查.md`：公开数据源与行情核对方法
- `05-配置逻辑说明.md`：每条规则为什么这么设，想改时改哪里

最快用法：把 `03-助手提示词.txt` 整段发给助手作为长期指令，每个交易日早上对它说「出今天的周选」。

### `skills/` 取数与分析技能
| 目录 | 作用 | 来源与许可 |
|---|---|---|
| `a-stock-data/` | A 股行情、K 线、资金流、龙虎榜、解禁等取数代码。`SKILL.md` 是精简路由表，`REFERENCE.md` 是完整代码，用 `sec.sh <§号>` 按小节读取，不要整篇读 | 第三方，上游 [simonlin1212/a-stock-data](https://github.com/simonlin1212/a-stock-data)，**Apache-2.0**，保留 `LICENSE` |
| `ashare-news-fetcher/` | 聚合抓取财联社、华尔街见闻、东财快讯、监管政策等公开快讯 | 第三方，上游 [daymade/claude-code-skills](https://github.com/daymade/claude-code-skills/tree/main/daymade-financial/ashare-news-fetcher)，**MIT**，已附上游 `LICENSE` |
| `stockaskill/` | 基于 AKShare 的多因子选股扫描、个股诊断与回测 | 第三方，上游 [axjing/stockaskill](https://github.com/axjing/stockaskill)，**Apache-2.0**，保留 `LICENSE` |
| `polymarket-anomaly/` | 可选：Polymarket 成交量尖峰摘要，只作情绪参考 | 本仓库作者自写，尖峰判断原理来自 polyoddwatcher（MIT，版权文件已附） |

对第三方技能所做的改动（Apache-2.0 要求声明）：
- 每个 `SKILL.md` 开头加了「仅供学习研究，不构成投资建议」声明；
- `a-stock-data/SKILL.md` 中的本机脚本路径改成相对路径；
- `a-stock-data/REFERENCE.md` 与 `stockaskill` 文档里作为示例出现的个别上市公司名称改成了「XX银行」「保险股」等通用说法；
- `stockaskill` 没有收录仅用于开发者协作的 `AGENTS.md`；
- `ashare-news-fetcher` 去掉了 `.gitignore`，补上了上游 `LICENSE`。

这些技能需要助手能运行 Python 并联网；做不到的话不装也行，周选方法里已经给了不依赖技能的备用做法（腾讯行情接口 + 公开网站）。

## 使用须知
- 价格、涨跌幅一律以行情接口当天返回为准，AI 不得凭记忆编造；拿不到就写「暂无」。
- 个人持仓、自选股、账户信息请不要写进提示词或仓库。
