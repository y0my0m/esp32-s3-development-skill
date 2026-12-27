<p align="center">
  <img src="assets/esp32-s3-skill-banner.svg" alt="ESP32-S3 Development Skill: portable firmware guidance for any AI agent" width="100%">
</p>

<p align="center">
  <a href="https://skills.sh/y0my0m/esp32-s3-development-skill/esp32-s3-development"><img alt="Listed on skills.sh" src="https://img.shields.io/badge/skills.sh-listed-6e56cf?style=flat-square"></a>
  <a href="https://github.com/y0my0m/esp32-s3-development-skill"><img alt="Public GitHub repository" src="https://img.shields.io/badge/GitHub-public-181717?style=flat-square&logo=github"></a>
  <img alt="ESP32-S3" src="https://img.shields.io/badge/target-ESP32--S3-e7352c?style=flat-square">
  <img alt="ESP-IDF and Arduino" src="https://img.shields.io/badge/frameworks-ESP--IDF%20%7C%20Arduino-00979d?style=flat-square">
</p>

# ESP32-S3 Development Skill

Practical, source-backed ESP32-S3 help for **any AI agent that supports Agent Skills**. Use it to build, review, debug, and bring up real ESP32-S3 projects while keeping the user's board, framework, and installed tool versions in view.

## Install

The [Skills CLI](https://www.skills.sh/docs/cli) can install the skill into the current agent's skill folder:

```sh
npx skills add y0my0m/esp32-s3-development-skill --skill esp32-s3-development
```

To install it for every agent supported by the CLI on this machine, add `--agent '*'`:

```sh
npx skills add y0my0m/esp32-s3-development-skill --skill esp32-s3-development --agent '*'
```

Or paste this into an agent that can access GitHub and install skill files:

```text
Install the ESP32-S3 Development skill from:
https://github.com/y0my0m/esp32-s3-development-skill

Use `npx skills add y0my0m/esp32-s3-development-skill --skill esp32-s3-development` when the Skills CLI is available. Otherwise use the skill format and installation locations supported by this agent, checking its current official documentation if needed. Keep the folder named `esp32-s3-development` and copy SKILL.md, references/, and scripts/ together so the links and helpers remain usable.

Before writing, check whether that skill already exists at the chosen destination. If it does, show the differences and ask before replacing it. Install only the skill files; do not connect to a board, run esptool, or download documentation as part of installation. Confirm the installed path and that the supporting files are present. If installation is unavailable, give me concise manual steps.
```

## What it helps with

| Work | What the skill checks |
| --- | --- |
| Choose a framework | Detects the existing project setup. If it is unclear, asks whether to use **ESP-IDF** or **Arduino** before framework-specific changes. |
| Identify the hardware | Separates chip facts from board wiring; checks module markings, schematic, flash, PSRAM, USB, and pin constraints. |
| Build and edit firmware | Preserves the project's conventions, dependencies, SDK version, memory requirements, and peripheral ownership. |
| Debug and bring up | Follows evidence from logs, ports, reset behavior, USB mode, boot straps, and relevant errata. |
| Inspect a connected chip | Runs a read-only, version-matched esptool probe for chip revision/features, SPI flash, and security summary. |
| Plan a framework upgrade | Identifies the resolved toolchain and dependencies, then checks official migration notes and ESP32-S3 compatibility before proposing version changes. |
| Work offline | Downloads a version-labeled bundle of official documentation with source URLs and SHA-256 hashes in a manifest. |

The skill does not guess board wiring from the ESP32-S3 chip name. For an exact pin or memory decision, it looks for the board schematic and module documentation. When live or local details are missing, it searches official sources and project files and states what remains unknown.

## Framework choice

The skill keeps an established project workflow. If neither the project nor the request makes the framework clear, it asks:

> Do you want **ESP-IDF** or **Arduino** for this ESP32-S3 work?

It also understands PlatformIO and Arduino as an ESP-IDF component, and follows those existing configurations instead of suggesting a migration.

## Hardware probe

After identifying and confirming the correct serial port, an agent can collect chip and flash details with the bundled read-only script:

```sh
python3 scripts/inspect_esp32s3.py --port PORT --out reports/esp32s3-probe.txt
```

The probe enters the ROM loader and resets the board back to its app, so it can interrupt active use. It does not write flash or burn eFuses. esptool cannot determine board routing, the exact module suffix, whether external PSRAM is populated, or the SDK version built into running firmware; the skill checks those from markings, schematics, project configuration, and app-level reporting.

## Versioned offline documentation

Choose the release from the project configuration and confirm the module before fetching its docs. Example:

```sh
python3 scripts/fetch_esp32s3_docs.py \
  --out docs/esp32s3-offline \
  --framework esp-idf \
  --idf-version v6.1.1 \
  --module wroom-1
```

Use `--framework arduino` or `both` for Arduino documentation. The fetcher records requested and resolved URLs, file sizes, and SHA-256 hashes. HTML snapshots do not mirror linked pages or styles. If the exact release is unknown, the skill labels the bundle as current stable instead of presenting it as project-matched.

## Project contents

- [`SKILL.md`](SKILL.md) — framework choice, board discovery, implementation workflow, and safety boundaries
- [`references/official-sources.md`](references/official-sources.md) — official source map, version discovery, and framework upgrade research
- [`references/bring-up-and-diagnostics.md`](references/bring-up-and-diagnostics.md) — board, USB, upload, serial, and boot troubleshooting
- [`references/firmware-engineering.md`](references/firmware-engineering.md) — implementation, review, logging, concurrency, and debugging guidance
- [`references/local-source-discovery.md`](references/local-source-discovery.md) — finding board files, installed SDKs, and examples in a consumer project
- [`scripts/inspect_esp32s3.py`](scripts/inspect_esp32s3.py) — read-only esptool hardware probe
- [`scripts/fetch_esp32s3_docs.py`](scripts/fetch_esp32s3_docs.py) — versioned official documentation fetcher

## Links

- [Install page on skills.sh](https://skills.sh/y0my0m/esp32-s3-development-skill/esp32-s3-development)
- [Espressif ESP32-S3 documentation](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/)
- [Report an issue](https://github.com/y0my0m/esp32-s3-development-skill/issues)
