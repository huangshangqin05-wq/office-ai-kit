---
name: polymarket-anomaly
description: 生成 Polymarket（预测市场）异常的纯文字摘要：成交量尖峰，以及可选的大额/鲸鱼交易。用于在 A 股周选末尾加「Polymarket 异常」小节，或用户问预测市场有什么异动、大单时使用。
---

> **仅供学习研究，不构成投资建议，股市有风险。**

# Polymarket 异常摘要

## 做什么
跑一条命令，得到纯文字摘要，再整理成 2 到 4 条中文：每条写「市场主题 + 买入或卖出约多少美元」。

## 使用
1. 运行：`bash skills/polymarket-anomaly/poly-digest.sh`，第一个参数可调成交量尖峰阈值（单位美元，默认 2000）。
2. 第一次运行只是建立基线，没有对比数据，会提示「本轮未检出尖峰」。隔几分钟再跑一次才会出对比结果。
3. 整理输出：2 到 4 条简体中文，不放链接、不放钱包地址，优先宏观、政治、科技相关大单，体育少写。没有明显异常就写「本周暂无显著异常」，不要编造。

## 依赖
- Python 3 和 `requests` 库：`pip install requests`
- 只访问 Polymarket 公开接口（gamma-api.polymarket.com），不需要任何密钥，也不发 Telegram。
- 数据缓存在本目录的 data 文件夹（自动创建，是本地 SQLite 文件）。

## 可选：大额/鲸鱼部分
安装开源工具 polymaster（Rust 编写，作者 neur0map）：
1. 安装 Rust，然后执行 `git clone https://github.com/neur0map/polymaster.git`，进入目录执行 `cargo build --release` 和 `cargo install --path .`
2. 配置只开 Polymarket，不配 webhook 和 Kalshi 密钥。
3. 在后台常驻运行 `poly watch --threshold 10000 --interval 10`，之后 `poly-digest.sh` 会自动带上 `poly history` 的结果。
不装这一步也能用，只是没有鲸鱼大单部分。

## 安全说明
spike_digest.py 只做 HTTP 读取和本地 SQLite 读写，没有 eval、exec、shell 调用。尖峰判断的原理来自 polyoddwatcher（MIT 协议，作者 Sgdva，版权文件已附），本脚本是针对无界面文字输出写的精简版。

## 注意
Polymarket 数据只作情绪参考，不是 A 股买卖依据。
