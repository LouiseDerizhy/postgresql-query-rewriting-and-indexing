#!/usr/bin/env python3
"""Hook PostToolUse (matcher: Bash|PowerShell) untuk Claude Code.

Menambahkan satu baris JSON per perintah Bash atau PowerShell ke logs/commands.log.
Hanya mencatat perintah yang dijalankan Claude Code, bukan yang diketik pengguna sendiri.
Menyimpan stdin apa adanya (perintah, waktu) dan tidak mengarang apa pun.
"""

import json
import sys
from datetime import datetime
from pathlib import Path

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)

cmd = (data.get("tool_input") or {}).get("command")
if not cmd:
    sys.exit(0)

root = Path(data.get("cwd") or ".")
log = root / "logs" / "commands.log"
log.parent.mkdir(parents=True, exist_ok=True)
rec = {
    "waktu": datetime.now().astimezone().isoformat(timespec="seconds"),
    "sesi": data.get("session_id"),
    "alat": data.get("tool_name"),
    "perintah": cmd,
}
with open(log, "a", encoding="utf-8") as f:
    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
