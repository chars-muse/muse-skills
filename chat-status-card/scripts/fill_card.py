#!/usr/bin/env python3
"""Fill the chat status card template with real context-usage numbers.

Usage:
  fill_card.py --used 124555 --limit 350000 --trigger 272000 --compactions 0 --out /tmp/status-card.html
"""
import argparse
import pathlib
import sys

LEVELS = [
    # (max_percent_exclusive, label, tag_bg, tag_fg, used_label, advice_class, advice)
    (50, "正常", "#35d07f", "#06351d", "#4ade80", "ok", "目前正常，不用壓縮，繼續聊就好。"),
    (65, "注意", "#f5c83c", "#4a3503", "#f5c83c", "warn", "注意區了，告一段落可以 /compact。"),
    (78, "該壓縮了", "#ff8c42", "#4a2403", "#ff8c42", "clear", "該壓縮了，建議打 /compact。"),
    (101, "接近自動壓縮", "#ff5a5a", "#4a0d0d", "#ff5a5a", "danger", "接近自動壓縮，建議打 /clear 或 /compact。"),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--used", type=int, required=True, help="used context tokens")
    ap.add_argument("--limit", type=int, required=True, help="context window limit tokens")
    ap.add_argument("--trigger", type=int, required=True, help="auto-compaction trigger tokens")
    ap.add_argument("--compactions", type=int, default=0, help="compactions since last /clear")
    ap.add_argument("--template", default=str(pathlib.Path(__file__).parent.parent / "assets" / "chat-status-card.html"))
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    if args.limit <= 0 or args.used < 0 or args.used > args.limit:
        print("invalid used/limit", file=sys.stderr)
        return 2

    percent = round(args.used / args.limit * 100)
    level = next(lv for lv in LEVELS if percent < lv[0])
    # Compaction-count warning can raise the level: 0-2 normal, 3-4 watch, 5-7 clear, >=8 near limit.
    count_level = 0 if args.compactions <= 2 else 1 if args.compactions <= 4 else 2 if args.compactions <= 7 else 3
    if count_level > LEVELS.index(level):
        level = LEVELS[count_level]

    values = {
        "PERCENT": str(percent),
        "USED": f"{args.used:,}",
        "REMAINING": f"{args.limit - args.used:,}",
        "TO_TRIGGER": f"{max(args.trigger - args.used, 0):,}",
        "COMPACTIONS": str(args.compactions),
        "RING_OFFSET": f"{326.7 * (1 - args.used / args.limit):.1f}",
        "LEVEL": level[1],
        "LEVEL_COLOR": level[2],
        "LEVEL_TEXT_COLOR": level[3],
        "USED_LABEL_COLOR": level[4],
        "ADVICE_CLASS": level[5],
        "ADVICE": level[6],
    }
    html = pathlib.Path(args.template).read_text(encoding="utf-8")
    # Strip the template header comment so its {{...}} mentions are not filled.
    if html.startswith("<!--") and "-->" in html:
        html = html.split("-->", 1)[1].lstrip("\n")
    for key, value in values.items():
        html = html.replace("{{" + key + "}}", value)
    if "{{" in html:
        print("unfilled placeholder remains", file=sys.stderr)
        return 3
    pathlib.Path(args.out).write_text(html, encoding="utf-8")
    print(f"{args.out} percent={percent} level={level[1]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
