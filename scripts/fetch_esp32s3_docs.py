#!/usr/bin/env python3
"""Download a small, version-labeled ESP32-S3 document bundle from Espressif.

Uses only Python's standard library. HTML pages are saved as individual offline
snapshots; their CSS, scripts, and cross-links are not mirrored. The manifest
records source/final URLs and SHA-256 hashes. No device is contacted.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from urllib.parse import urlsplit


IDF_PAGES = (
    "get-started/index.html",
    "api-reference/peripherals/gpio.html",
    "api-reference/peripherals/usb_device.html",
    "api-guides/external-ram.html",
    "api-guides/partition-tables.html",
    "api-reference/system/ota.html",
    "api-guides/wifi-driver/overview.html",
    "api-guides/ble/overview.html",
    "api-guides/jtag-debugging/index.html",
    "security/secure-boot-v2.html",
    "security/flash-encryption.html",
)

ARDUINO_PAGES = (
    "getting_started.html",
    "guides/tools_menu.html",
    "libraries/usb.html",
    "libraries/usb_host.html",
    "tutorials/cdc_dfu_flash.html",
    "troubleshooting.html",
)

ESPTOOL_PAGES = (
    "index.html",
    "advanced-topics/boot-mode-selection.html",
    "troubleshooting.html",
)

STATIC_DOCS = {
    "esp32-s3_datasheet_en.pdf": "https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf",
    "esp32-s3_technical_reference_manual_en.pdf": "https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf",
}
MODULE_DOCS = {
    "wroom-1": (
        "esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf",
        "https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf",
    ),
    "wroom-2": (
        "esp32-s3-wroom-2_datasheet_en.pdf",
        "https://documentation.espressif.com/esp32-s3-wroom-2_datasheet_en.pdf",
    ),
}
ERRATA_URL = "https://docs.espressif.com/projects/esp-chip-errata/en/latest/esp32s3/index.html"


def fetch(url: str, destination: Path, timeout: float) -> dict[str, str | int]:
    request = Request(url, headers={"User-Agent": "esp32-s3-development-skill-doc-fetcher/1.0"})
    with urlopen(request, timeout=timeout) as response:
        body = response.read()
        final_url = response.geturl()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(body)
    return {
        "source_url": url,
        "final_url": final_url,
        "path": str(destination),
        "bytes": len(body),
        "sha256": hashlib.sha256(body).hexdigest(),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="destination directory for downloaded files")
    parser.add_argument("--framework", choices=("none", "esp-idf", "arduino", "both"), default="esp-idf", help="none downloads only hardware PDFs; other choices also download framework/esptool HTML pages")
    parser.add_argument("--idf-version", default="stable", help="exact ESP-IDF docs tag or stable/latest (default: stable)")
    parser.add_argument("--arduino-version", default="latest", help="Arduino-ESP32 docs version path (default: latest)")
    parser.add_argument("--esptool-version", default="latest", help="esptool docs version path (default: latest)")
    parser.add_argument("--module", choices=("wroom-1", "wroom-2"), help="include a confirmed module datasheet; omit if module is unknown")
    parser.add_argument("--timeout", type=float, default=15.0, help="per-file network timeout in seconds (default: 15)")
    args = parser.parse_args()
    if not 1 <= args.timeout <= 180:
        parser.error("--timeout must be between 1 and 180 seconds")

    version_values = (args.idf_version, args.arduino_version, args.esptool_version)
    if any(not re.fullmatch(r"(?:stable|latest|v?\d+\.\d+(?:\.\d+)?(?:-[A-Za-z0-9.-]+)?)", value) for value in version_values):
        parser.error("version arguments must be stable, latest, or a docs version tag such as v6.0.3")

    out = args.out.expanduser().resolve()
    stamp = datetime.now(timezone.utc).isoformat()
    manifest: dict[str, object] = {
        "captured_utc": stamp,
        "chip_family": "ESP32-S3",
        "framework_selection": args.framework,
        "requested_versions": {
            "esp_idf": args.idf_version if args.framework in ("esp-idf", "both") else None,
            "arduino_esp32_docs": args.arduino_version if args.framework in ("arduino", "both") else None,
            "esptool_docs": args.esptool_version if args.framework != "none" else None,
        },
        "module_datasheet": args.module,
        "files": [],
        "failures": [],
        "note": "HTML snapshots do not mirror external assets or linked pages. See each page's original/final URL for the live source.",
    }
    files: list[dict[str, str | int]] = []
    failures: list[dict[str, str]] = []
    unreachable_hosts: set[str] = set()

    jobs: list[tuple[str, Path]] = [(url, out / name) for name, url in STATIC_DOCS.items()]
    if args.framework != "none":
        jobs.append((ERRATA_URL, out / "errata" / "esp32s3.html"))
    if args.module:
        name, url = MODULE_DOCS[args.module]
        jobs.append((url, out / name))

    if args.framework in ("esp-idf", "both"):
        base = f"https://docs.espressif.com/projects/esp-idf/en/{args.idf_version}/esp32s3/"
        jobs.extend((base + page, out / "esp-idf" / args.idf_version / page) for page in IDF_PAGES)
    if args.framework in ("arduino", "both"):
        base = f"https://docs.espressif.com/projects/arduino-esp32/en/{args.arduino_version}/"
        jobs.extend((base + page, out / "arduino-esp32" / args.arduino_version / page) for page in ARDUINO_PAGES)

    if args.framework != "none":
        base = f"https://docs.espressif.com/projects/esptool/en/{args.esptool_version}/esp32s3/"
        jobs.extend((base + page, out / "esptool" / args.esptool_version / page) for page in ESPTOOL_PAGES)

    interrupted = False
    try:
        for index, (url, destination) in enumerate(jobs, start=1):
            host = urlsplit(url).netloc
            if host in unreachable_hosts:
                failures.append({"url": url, "error": "skipped after an earlier connection failure to this host"})
                print(f"[{index}/{len(jobs)}] skipped {url} (host already unreachable)", file=sys.stderr, flush=True)
                continue
            try:
                entry = fetch(url, destination, args.timeout)
                entry["path"] = str(Path(entry["path"]).relative_to(out))
                files.append(entry)
                print(f"[{index}/{len(jobs)}] downloaded {entry['path']}", flush=True)
            except (HTTPError, URLError, TimeoutError, OSError) as exc:
                failure = {"url": url, "error": str(exc)}
                failures.append(failure)
                if not isinstance(exc, HTTPError):
                    unreachable_hosts.add(host)
                print(f"[{index}/{len(jobs)}] failed {url}: {exc}", file=sys.stderr, flush=True)
            time.sleep(0.05)
    except KeyboardInterrupt:
        interrupted = True
        print("Interrupted; writing a manifest for the files fetched so far.", file=sys.stderr)

    manifest["files"] = files
    manifest["failures"] = failures
    out.mkdir(parents=True, exist_ok=True)
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Manifest: {out / 'manifest.json'}")
    return 130 if interrupted else (1 if failures else 0)


if __name__ == "__main__":
    raise SystemExit(main())
