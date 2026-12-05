#!/usr/bin/env bash
# 用法: sec.sh 1.2      打印 §1.2 小节（含代码）
#       sec.sh antiban  东财防封章节
#       sec.sh prereq   前置：依赖+通用 helper（norm_ticker/em_get 等；调用东财类端点前先读）
#       sec.sh layer 3  打印整层（如 Layer 3）
#       sec.sh faq|tail 其余尾部章节
F="$(dirname "$0")/REFERENCE.md"
case "$1" in
 antiban) awk '/^## 数据源优先级/{p=1} /^## When to Activate/{p=0} p' "$F";;
 prereq) awk '/^## Prerequisites/{p=1} /^## Layer 1/{p=0} p' "$F";;
 layer) awk -v n="$2" '$0 ~ "^## Layer "n"[: ]"{p=1;next} p&&/^## /{p=0} p' "$F";;
 tail) awk '/^## Layer 15/{p=1;next} p' "$F" | awk '/^## /{p=1} p';;
 *) awk -v s="$1" 'BEGIN{pat="^### "s"[ .]"} $0 ~ pat{p=1;print;next} p&&/^(### |## )/{p=0} p' "$F";;
esac
