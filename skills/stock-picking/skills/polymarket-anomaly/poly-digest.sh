#!/usr/bin/env bash
# 用法: bash poly-digest.sh [成交量尖峰阈值，默认 2000 美元]
# 输出纯文字的 Polymarket 异常摘要：成交量尖峰 +（如已安装 poly）大额/鲸鱼历史
set -u
DIR="$(cd "$(dirname "$0")" && pwd)"
THRESH="${1:-2000}"
echo "======== Polymarket 异常摘要 ========"
echo
POLYODD_DATA="$DIR/data" python3 "$DIR/spike_digest.py" --threshold "$THRESH" || echo "（尖峰摘要失败）"
echo
if command -v poly >/dev/null 2>&1; then
  echo "【大额/鲸鱼】"
  poly history --limit 20 --platform polymarket 2>/dev/null || echo "暂无鲸鱼告警记录（需要先常驻运行 poly watch）"
else
  echo "（未安装 poly，已跳过大额/鲸鱼部分，可选安装，见 SKILL.md）"
fi
echo
echo "======== 结束 ========"
