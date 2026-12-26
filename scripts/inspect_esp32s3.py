#!/usr/bin/env python3
"""Read chip, flash, and security-summary information from a connected ESP32-S3.

Requires an installed esptool CLI. This helper does not write flash or burn eFuses.
The default reset sequence enters the ROM downloader and returns the chip to its
application after each query.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


MAC_RE = re.compile(r"(?i)\b(?:[0-9a-f]{2}[:-]){5}[0-9a-f]{2}\b")
VERSION_RE = re.compile(r"esptool(?:\.py)?\s+v?(\d+)\.", re.IGNORECASE)


def run(argv: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(argv, check=False, text=True, capture_output=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", required=True, help="confirmed serial port, e.g. /dev/cu.usbserial-... or COM5")
    parser.add_argument("--esptool", default="esptool", help="esptool v4/v5 executable (default: esptool on PATH)")
    parser.add_argument("--out", type=Path, help="optional path for the local text report")
    args = parser.parse_args()

    executable = shutil.which(args.esptool)
    if executable is None:
        print(f"Cannot find {args.esptool!r} on PATH. Activate the project's Espressif environment or install esptool.", file=sys.stderr)
        return 2

    version_result = run([executable, "version"])
    version_text = (version_result.stdout + version_result.stderr).strip()
    match = VERSION_RE.search(version_text)
    if version_result.returncode != 0 or not match:
        print("Could not identify the esptool version. Run `esptool version` and use the matching CLI syntax.", file=sys.stderr)
        return 2
    major = int(match.group(1))
    sections = [
        "# Read-only ESP32-S3 identification report",
        f"Captured UTC: {datetime.now(timezone.utc).isoformat()}",
        f"Port: {args.port}",
        f"Tool: {version_text}",
        "Note: esptool identifies the SoC and SPI flash, not the board wiring, module silkscreen, PSRAM population, or firmware SDK version.",
        "",
    ]

    for command in ("chip-id", "flash-id", "get-security-info"):
        if major >= 5:
            cli_command = command
            before, after = "default-reset", "hard-reset"
        else:
            cli_command = command.replace("-", "_")
            before, after = "default_reset", "hard_reset"
        argv = [executable, "--chip", "esp32s3", "--port", args.port, "--before", before, "--after", after, cli_command]
        result = run(argv)
        output = MAC_RE.sub("[MAC redacted]", (result.stdout + result.stderr).strip())
        sections.extend([f"## {command}", f"Command: {' '.join(argv)}", output or "(no output)", ""])
        if result.returncode != 0:
            print("\n".join(sections), file=sys.stderr)
            print("A query failed. Check that the port is the ESP32-S3 connector and is not held by a serial monitor.", file=sys.stderr)
            return result.returncode or 1

    report = "\n".join(sections).rstrip() + "\n"
    print(report, end="")
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(report, encoding="utf-8")
        print(f"Saved report to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
