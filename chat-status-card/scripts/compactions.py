#!/usr/bin/env python3
"""Compaction-count baseline bookkeeping for the chat status card.

The card shows compactions since the last /clear. The system table
agent.agent_compactions only gives a cumulative total per agent, so the
total at clear time must be recorded as a baseline; card count =
current total - baseline. Without a baseline, show the cumulative total
labelled as such instead of inventing a since-clear number.

Usage:
  compactions.py record-clear --chat-id <chat_id> --total <total_at_clear>
  compactions.py count --chat-id <chat_id> --total <current_total>
  # count prints: display=<text> since_clear=<n|-> mode=<since_clear|cumulative>
"""
import argparse
import datetime
import json
import pathlib

DEFAULT_FILE = pathlib.Path.home() / "workspace" / "card-shots" / "compaction-baselines.json"


def load(path: pathlib.Path) -> dict:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default=str(DEFAULT_FILE), help="baseline JSON file")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("record-clear", "count"):
        p = sub.add_parser(name)
        p.add_argument("--chat-id", required=True)
        p.add_argument("--total", type=int, required=True, help="cumulative compaction total")
        p.add_argument("--at", default=None, help="ISO time of the clear (record-clear only)")
    args = ap.parse_args()
    path = pathlib.Path(args.file)
    data = load(path)

    if args.cmd == "record-clear":
        at = args.at or datetime.datetime.now(datetime.timezone.utc).isoformat()
        data[args.chat_id] = {"baseline_total": args.total, "clear_at": at}
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"recorded chat={args.chat_id} baseline_total={args.total} clear_at={at}")
        return 0

    entry = data.get(args.chat_id)
    if entry and isinstance(entry.get("baseline_total"), int) and args.total >= entry["baseline_total"]:
        since = args.total - entry["baseline_total"]
        print(f"display={since} since_clear={since} mode=since_clear")
    else:
        print(f"display=累計 {args.total} since_clear=- mode=cumulative")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
