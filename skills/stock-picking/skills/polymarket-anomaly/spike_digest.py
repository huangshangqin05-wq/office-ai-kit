#!/usr/bin/env python3
"""One-shot / two-pass volume-spike digest for morning briefs. No Streamlit, no Telegram."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sqlite3
import sys
import time

import requests

GAMMA = "https://gamma-api.polymarket.com/events"
DATA_DIR = os.environ.get(
    "POLYODD_DATA",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "data"),
)
DB_PATH = os.path.join(DATA_DIR, "market_history.db")


def human_vol(n: float) -> str:
    if n >= 1_000_000:
        return f"${n/1_000_000:.2f}M"
    if n >= 1_000:
        return f"${n/1_000:.1f}K"
    return f"${n:.0f}"


def init_db(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    conn = sqlite3.connect(path)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS vol_history (
            market_id TEXT PRIMARY KEY,
            title TEXT,
            last_volume REAL,
            last_odds TEXT,
            last_updated TEXT
        )"""
    )
    conn.commit()
    conn.close()


def fetch_events(limit: int = 80) -> list[dict]:
    out: list[dict] = []
    offset = 0
    batch = 50
    while len(out) < limit:
        r = requests.get(
            GAMMA,
            params={"limit": batch, "active": "true", "closed": "false", "offset": offset},
            timeout=30,
        )
        r.raise_for_status()
        chunk = r.json() or []
        if not chunk:
            break
        out.extend(chunk)
        offset += batch
        time.sleep(0.05)
    # de-dupe
    uniq = {str(e["id"]): e for e in out if "id" in e}
    return list(uniq.values())[:limit]


def detect_spikes(events: list[dict], threshold: float) -> list[dict]:
    init_db(DB_PATH)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    now = dt.datetime.now().isoformat()
    spikes = []
    for ev in events:
        mid = str(ev["id"])
        title = ev.get("title") or ""
        vol = float(ev.get("volume") or 0)
        cur.execute("SELECT last_volume FROM vol_history WHERE market_id=?", (mid,))
        row = cur.fetchone()
        if row is not None:
            diff = vol - float(row[0] or 0)
            if diff >= threshold:
                spikes.append(
                    {
                        "title": title,
                        "diff": diff,
                        "volume": vol,
                        "url": "https://polymarket.com/event/" + (ev.get("slug") or ""),
                    }
                )
        cur.execute(
            """INSERT INTO vol_history (market_id, title, last_volume, last_odds, last_updated)
               VALUES (?, ?, ?, ?, ?)
               ON CONFLICT(market_id) DO UPDATE SET
                 last_volume=excluded.last_volume,
                 last_updated=excluded.last_updated,
                 title=excluded.title""",
            (mid, title, vol, "", now),
        )
    conn.commit()
    conn.close()
    spikes.sort(key=lambda x: x["diff"], reverse=True)
    return spikes


def format_text(spikes: list[dict], threshold: float, note: str = "") -> str:
    lines = [
        f"【Polymarket 成交量尖峰】阈值 {human_vol(threshold)}"
        + (f"（{note}）" if note else ""),
        f"时间：{dt.datetime.now().strftime('%Y-%m-%d %H:%M')}（Asia/Shanghai 机器本地）",
    ]
    if not spikes:
        lines.append("本轮未检出尖峰（若刚初始化基线，需隔几分钟再跑一次对比）。")
        return "\n".join(lines)
    for i, s in enumerate(spikes[:15], 1):
        lines.append(
            f"{i}. {s['title']} | 增量 {human_vol(s['diff'])} | 现量 {human_vol(s['volume'])}"
        )
        if s.get("url"):
            lines.append(f"   {s['url']}")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="PolyOddWatcher volume-spike text digest")
    ap.add_argument("--threshold", type=float, default=2000.0)
    ap.add_argument("--limit", type=int, default=80)
    ap.add_argument(
        "--baseline-wait",
        type=int,
        default=0,
        help="If >0: first pass writes baseline, sleep N seconds, second pass reports spikes",
    )
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.baseline_wait > 0:
        events = fetch_events(args.limit)
        detect_spikes(events, args.threshold)  # establish baseline
        time.sleep(args.baseline_wait)
        events = fetch_events(args.limit)
        spikes = detect_spikes(events, args.threshold)
        note = f"双次采样间隔 {args.baseline_wait}s"
    else:
        events = fetch_events(args.limit)
        spikes = detect_spikes(events, args.threshold)
        note = "单次采样（相对上次本地基线）"

    if args.json:
        print(json.dumps({"spikes": spikes, "threshold": args.threshold}, ensure_ascii=False, indent=2))
    else:
        print(format_text(spikes, args.threshold, note))
    return 0


if __name__ == "__main__":
    sys.exit(main())
