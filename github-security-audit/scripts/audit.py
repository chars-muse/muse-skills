#!/usr/bin/env python3
"""GitHub 資安稽核 helper：建立基準快照並比對異常。

設計原則：
- 只讀取檔案位元組計算雜湊，永不執行目標目錄內的任何程式碼或 git 指令。
- commit 清單由外部（GitHub API / 連接器）提供為 JSON，本工具不連網。
- compare 永不寫入基準；基準更新必須由人明確執行 accept，且異常未處置前禁止 accept。

子命令：
  snapshot  --root DIR [--root DIR ...] --out snap.json [--cred PATH ...]
  baseline  --snapshot snap.json --commits commits.json --out baseline.json
            [--author "Name <email>" ...] [--message-pattern REGEX]
  compare   --baseline baseline.json --snapshot snap.json --commits commits.json
            --out report.json
  accept    --baseline baseline.json --snapshot snap.json --commits commits.json

commits.json 格式：[{"sha": "...", "author": "Name <email>", "date": "ISO8601",
                      "message": "...", "repo": "owner/name"}, ...]

結束碼：0 = 無異常；2 = 發現異常；1 = 執行錯誤（檢查失敗，視同未檢查）。
"""

import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone

SCRIPT_EXTS = {".sh", ".bash", ".py", ".js", ".mjs", ".ts", ".rb", ".pl", ".ps1",
               ".bat", ".cmd", ".exe", ".dll", ".so", ".dylib", ".bin"}
SKIP_DIRS = {".git", "__pycache__", "node_modules"}


def now_iso():
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def hash_file(path):
    h256 = hashlib.sha256()
    h1 = hashlib.sha1()
    size = os.path.getsize(path)
    h1.update(b"blob %d\0" % size)
    with open(path, "rb") as f:
        while True:
            chunk = f.read(1 << 20)
            if not chunk:
                break
            h256.update(chunk)
            h1.update(chunk)
    return {"sha256": h256.hexdigest(), "git_blob_sha1": h1.hexdigest(),
            "size": size}


def snapshot_root(root):
    files = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, root)
            try:
                files[rel] = hash_file(full)
            except OSError as e:
                files[rel] = {"error": str(e)}
    return files


def listening_ports():
    """讀 /proc/net/tcp{,6} 取 LISTEN 埠，不執行外部指令。"""
    ports = set()
    for proc_file in ("/proc/net/tcp", "/proc/net/tcp6"):
        try:
            with open(proc_file) as f:
                next(f, None)
                for line in f:
                    parts = line.split()
                    if len(parts) > 3 and parts[3] == "0A":  # TCP_LISTEN
                        ports.add(int(parts[1].split(":")[1], 16))
        except OSError:
            continue
    return sorted(ports)


def cred_meta(paths):
    meta = {}
    for p in paths:
        try:
            st = os.stat(p)
            meta[p] = {"mode": oct(st.st_mode & 0o777),
                       "mtime": datetime.fromtimestamp(
                           st.st_mtime, timezone.utc).astimezone().isoformat(
                           timespec="seconds"),
                       "size": st.st_size}
        except OSError as e:
            meta[p] = {"error": str(e)}
    return meta


def cmd_snapshot(args):
    snap = {"taken_at": now_iso(), "roots": {}, "listening_ports": listening_ports(),
            "credentials": cred_meta(args.cred or [])}
    for root in args.root:
        snap["roots"][root] = snapshot_root(root)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(snap, f, ensure_ascii=False, indent=1, sort_keys=True)
    total = sum(len(v) for v in snap["roots"].values())
    print(f"snapshot: {total} files, {len(snap['listening_ports'])} listening ports -> {args.out}")
    return 0


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def cmd_baseline(args):
    snap = load_json(args.snapshot)
    commits = load_json(args.commits)
    authors = sorted(set(args.author or []) |
                     {c.get("author", "") for c in commits})
    base = {"created_at": now_iso(), "updated_at": now_iso(),
            "snapshot": snap, "known_authors": authors,
            "message_pattern": args.message_pattern,
            "last_commit_sha": {c.get("repo", "?"): c.get("sha") for c in commits[:1]},
            "commit_shas_seen": sorted({c.get("sha") for c in commits})}
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(base, f, ensure_ascii=False, indent=1, sort_keys=True)
    print(f"baseline: {len(authors)} known authors, "
          f"{sum(len(v) for v in snap['roots'].values())} files -> {args.out}")
    return 0


def compare(base, snap, commits):
    anomalies = []
    seen_shas = set(base.get("commit_shas_seen", []))
    known_authors = set(base.get("known_authors", []))
    pattern = base.get("message_pattern")
    for c in commits:
        if c.get("sha") in seen_shas:
            continue
        author = c.get("author", "")
        if author not in known_authors:
            anomalies.append({
                "type": "unknown_author_commit", "severity": "high",
                "repo": c.get("repo"), "sha": c.get("sha"), "author": author,
                "date": c.get("date"), "message": (c.get("message") or "")[:200],
                "advice": "疑似冒充推送：先改 GitHub 密碼並撤銷權杖，再還原此 commit。"})
        elif pattern and not re.search(pattern, c.get("message") or ""):
            anomalies.append({
                "type": "unusual_message_commit", "severity": "medium",
                "repo": c.get("repo"), "sha": c.get("sha"), "author": author,
                "date": c.get("date"), "message": (c.get("message") or "")[:200],
                "advice": "作者已知但訊息格式不符慣例，確認是否為本人操作。"})

    base_roots = base["snapshot"]["roots"]
    for root, files in snap["roots"].items():
        base_files = base_roots.get(root)
        if base_files is None:
            anomalies.append({"type": "new_root", "severity": "medium", "root": root,
                              "advice": "快照多了基準沒有的目錄，確認監控範圍。"})
            continue
        for rel, info in files.items():
            if rel not in base_files:
                ext = os.path.splitext(rel)[1].lower()
                sev = "high" if ext in SCRIPT_EXTS else "medium"
                anomalies.append({
                    "type": "new_file", "severity": sev, "root": root, "file": rel,
                    "sha256": info.get("sha256"),
                    "advice": "遠端/本機多出基準沒有的檔案；執行檔或腳本一律先視為可疑，不要執行。"})
            elif info.get("sha256") != base_files[rel].get("sha256"):
                anomalies.append({
                    "type": "changed_file", "severity": "high", "root": root,
                    "file": rel, "baseline_sha256": base_files[rel].get("sha256"),
                    "current_sha256": info.get("sha256"),
                    "advice": "內容與基準不一致：確認是否為已知推送，否則視為竄改並還原。"})
        for rel in base_files:
            if rel not in files:
                anomalies.append({
                    "type": "missing_file", "severity": "medium", "root": root,
                    "file": rel,
                    "advice": "基準有的檔案消失：確認是否為已知刪除。"})

    base_ports = set(base["snapshot"].get("listening_ports", []))
    for p in snap.get("listening_ports", []):
        if p not in base_ports:
            anomalies.append({"type": "new_listening_port", "severity": "medium",
                              "port": p,
                              "advice": "新的監聽埠：確認是哪個程序在聽，非已知服務視為異常。"})

    base_creds = base["snapshot"].get("credentials", {})
    for path, meta in snap.get("credentials", {}).items():
        old = base_creds.get(path)
        if old and (meta.get("mode") != old.get("mode") or
                    meta.get("mtime") != old.get("mtime")):
            anomalies.append({
                "type": "credential_meta_changed", "severity": "high", "file": path,
                "baseline": old, "current": meta,
                "advice": "憑證檔權限或修改時間變了：確認是否為本人操作，否則立即輪替憑證。"})
    return anomalies


def cmd_compare(args):
    base = load_json(args.baseline)
    snap = load_json(args.snapshot)
    commits = load_json(args.commits)
    anomalies = compare(base, snap, commits)
    report = {"checked_at": now_iso(), "baseline_updated_at": base.get("updated_at"),
              "anomaly_count": len(anomalies), "anomalies": anomalies,
              "status": "anomaly" if anomalies else "clean"}
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1, sort_keys=True)
    print(f"compare: {report['status']} ({len(anomalies)} anomalies) -> {args.out}")
    for a in anomalies:
        print(f"  [{a['severity']}] {a['type']}: "
              f"{a.get('file') or a.get('sha') or a.get('port') or a.get('root')}")
    return 2 if anomalies else 0


def cmd_accept(args):
    """處置完成後才可執行：把目前狀態寫成新基準。"""
    base = load_json(args.baseline)
    snap = load_json(args.snapshot)
    commits = load_json(args.commits)
    anomalies = compare(base, snap, commits)
    if anomalies and not args.force:
        print(f"accept 拒絕：仍有 {len(anomalies)} 項未處置異常。"
              "先處置再 accept，或用 --force 明確承擔（不建議）。", file=sys.stderr)
        return 2
    base["snapshot"] = snap
    base["updated_at"] = now_iso()
    base["commit_shas_seen"] = sorted(set(base.get("commit_shas_seen", [])) |
                                      {c.get("sha") for c in commits})
    base["known_authors"] = sorted(set(base.get("known_authors", [])) |
                                   {c.get("author", "") for c in commits})
    with open(args.baseline, "w", encoding="utf-8") as f:
        json.dump(base, f, ensure_ascii=False, indent=1, sort_keys=True)
    print(f"baseline updated: {args.baseline}")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("snapshot")
    p.add_argument("--root", action="append", required=True)
    p.add_argument("--cred", action="append")
    p.add_argument("--out", required=True)
    p.set_defaults(fn=cmd_snapshot)

    p = sub.add_parser("baseline")
    p.add_argument("--snapshot", required=True)
    p.add_argument("--commits", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--author", action="append")
    p.add_argument("--message-pattern")
    p.set_defaults(fn=cmd_baseline)

    p = sub.add_parser("compare")
    p.add_argument("--baseline", required=True)
    p.add_argument("--snapshot", required=True)
    p.add_argument("--commits", required=True)
    p.add_argument("--out", required=True)
    p.set_defaults(fn=cmd_compare)

    p = sub.add_parser("accept")
    p.add_argument("--baseline", required=True)
    p.add_argument("--snapshot", required=True)
    p.add_argument("--commits", required=True)
    p.add_argument("--force", action="store_true")
    p.set_defaults(fn=cmd_accept)

    args = ap.parse_args()
    try:
        return args.fn(args)
    except (OSError, json.JSONDecodeError) as e:
        print(f"檢查失敗（視同未檢查，不可當正常）：{e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
