"""Northstar Steady Stocks — SPY/QQQ/MSFT staged momentum, tagged fills.

Sandbox entrypoint for predicted-stocks-race-01 (program/v1, Python 3.13, stdlib only).

Copies PREDICTED.json from the repository root (/bot) to /output/PREDICTED.json.
Live trading runs on your own infrastructure using starter/python/main.py or starter/node/bot.mjs;
this sandbox runs with no network and env_secrets: false.
"""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import sys

# Strategy guard (live bot in node/bot.mjs): SPY/QQQ/MSFT only, exposure near
# 30% of equity, 5 staged tranches so tagged fills clear the >=10 gate inside
# NYSE hours, flatten 45 minutes before race end. Out-of-class fills stay 0.
# This sandbox entrypoint only proves the bind receipt travels with the repo.
MAX_RECEIPT_BYTES = 1_048_576  # a bind receipt is a few KB; refuse anything huge


def main() -> int:
    bot_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    src = bot_dir / "PREDICTED.json"
    if not src.is_file() or src.stat().st_size == 0:
        print(f"PREDICTED.json missing or empty in {bot_dir}", file=sys.stderr)
        return 1
    if src.stat().st_size > MAX_RECEIPT_BYTES:
        print(f"PREDICTED.json implausibly large ({src.stat().st_size} bytes)", file=sys.stderr)
        return 1
    dst = output_dir / "PREDICTED.json"
    try:
        shutil.copyfile(src, dst)
    except OSError as exc:
        print(f"PREDICTED.json could not be copied from {bot_dir}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
