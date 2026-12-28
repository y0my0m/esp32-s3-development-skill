<p align="center">
  <img src="assets/SVG%20Banner%20Create.svg" alt="ESP32-S3 Development: board-aware workflows from first flash to debugging" width="100%">
</p>

<p align="center">
  <a href="https://skills.sh/y0my0m/esp32-s3-development/esp32-s3-development"><img alt="Listed on skills.sh" src="https://img.shields.io/badge/skills.sh-listed-6e56cf?style=flat-square"></a>
  <a href="https://github.com/y0my0m/esp32-s3-development"><img alt="Public GitHub repository" src="https://img.shields.io/badge/GitHub-public-181717?style=flat-square&logo=github"></a>
  <img alt="ESP32-S3" src="https://img.shields.io/badge/target-ESP32--S3-e7352c?style=flat-square">
  <img alt="ESP-IDF and Arduino" src="https://img.shields.io/badge/frameworks-ESP--IDF%20%7C%20Arduino-00979d?style=flat-square">
</p>

# ESP32-S3 Development

*Somewhere between a chip and a world, a little board wakes up.*

This skill helps an AI agent work with real ESP32-S3 projects: the board on the desk, the framework in the repo, the USB cable that may or may not be data-capable, the pins with jobs already waiting for them. It follows the evidence before it touches the map.

## Bring it into your agent

Install the skill with the [Skills CLI](https://www.skills.sh/docs/cli):

```sh
npx skills add y0my0m/esp32-s3-development --skill esp32-s3-development
```

To install for every agent supported by the CLI:

```sh
npx skills add y0my0m/esp32-s3-development --skill esp32-s3-development --agent '*'
```

Or give this to an agent that can access GitHub:

```text
Install the ESP32-S3 Development skill from:
https://github.com/y0my0m/esp32-s3-development

Use the Skills CLI when available. Otherwise follow the agent's current skill format and install SKILL.md, references/, and scripts/ together in a folder named esp32-s3-development. Check for an existing copy and show differences before replacing it. Install the files only; do not probe a board or download documentation during installation. Confirm the installed path and supporting files.
```

## What it helps with

| When the board… | The skill… |
| --- | --- |
| has a framework already | reads the project first and keeps its existing workflow; if unclear, asks whether to use ESP-IDF or Arduino |
| has a forest of pins | checks the exact board, module, schematic, USB routing, flash, PSRAM, and boot straps before recommending connections |
| needs code or a diagnosis | follows the project's SDK, dependencies, memory limits, peripheral ownership, logs, and relevant errata |
| needs a closer look | can run a read-only, version-matched esptool probe after the serial port is confirmed |
| needs maps for offline work | fetches version-labeled Espressif docs and saves source URLs and SHA-256 hashes in a manifest |
| is due for an upgrade | checks the resolved toolchain, migration guide, release notes, silicon revision, and component compatibility |

The ESP32-S3 name alone does not reveal a board's wiring. A datasheet can describe the chip; the schematic tells where the traces actually go. When a detail is unknown, the skill looks for evidence and says what is still missing.

## A couple of field tools

### Read the chip

After confirming the correct serial port, collect chip, flash, and security-summary details:

```sh
python3 scripts/inspect_esp32s3.py --port PORT --out reports/esp32s3-probe.txt
```

The probe resets the board into the ROM loader and back to the app, so it can interrupt active use. It does not write flash or burn eFuses. It cannot identify board routing, the exact module suffix, external PSRAM population, or the SDK version compiled into running firmware.

### Pack a small offline library

Choose versions from the project configuration, and confirm the module before requesting its datasheet:

```sh
python3 scripts/fetch_esp32s3_docs.py \
  --out docs/esp32s3-offline \
  --framework esp-idf \
  --idf-version v6.1.1 \
  --module wroom-1
```

Use `--framework arduino` or `both` for Arduino docs. HTML snapshots do not mirror their linked pages or styles. If the project release is unknown, the bundle is labeled as current stable.

## Inside the field kit

- [`SKILL.md`](SKILL.md) — the main workflow, framework choice, hardware discovery, and safety boundaries
- [`references/firmware-engineering.md`](references/firmware-engineering.md) — implementation, review, logs, concurrency, and debugging
- [`references/bring-up-and-diagnostics.md`](references/bring-up-and-diagnostics.md) — USB, upload, serial, and boot troubleshooting
- [`references/local-source-discovery.md`](references/local-source-discovery.md) — finding board files, SDKs, and examples
- [`references/official-sources.md`](references/official-sources.md) — official documentation and version research
- [`scripts/inspect_esp32s3.py`](scripts/inspect_esp32s3.py) — read-only chip probe
- [`scripts/fetch_esp32s3_docs.py`](scripts/fetch_esp32s3_docs.py) — versioned offline documentation fetcher

## Follow the signal

- [Install on skills.sh](https://skills.sh/y0my0m/esp32-s3-development/esp32-s3-development)
- [ESP32-S3 documentation](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/)
- [Open an issue](https://github.com/y0my0m/esp32-s3-development/issues)
