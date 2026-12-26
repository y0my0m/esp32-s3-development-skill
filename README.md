# ESP32-S3 Development skill

A portable agent skill for developing, debugging, and reviewing firmware and board integrations for Espressif ESP32-S3 hardware.

It supports ESP-IDF, Arduino-ESP32, and existing PlatformIO/component workflows. When the project does not reveal the framework, it asks whether to use ESP-IDF or Arduino before framework-dependent changes.

## Features

- Researches current, target-specific Espressif documentation and searches local SDK/examples.
- Checks the exact board/module and warns about S3 pin, USB, flash, PSRAM, and boot-strap differences.
- Includes read-only esptool discovery for silicon revision/features, SPI flash identification, and security summary.
- Can download a version-labeled offline bundle of official S3, ESP-IDF/Arduino, esptool, errata, and confirmed module docs. A manifest records source URLs and SHA-256 hashes.

## Install through any agent

The simplest agent-neutral install is through the [Skills CLI](https://www.skills.sh/docs/cli):

```sh
npx skills add y0my0m/esp32-s3-development-skill
```

Copy this prompt into an agent that can access files and install skills on your machine:

```text
Install the ESP32-S3 Development skill from this repository:
https://github.com/y0my0m/esp32-s3-development-skill

If the Skills CLI is available, install it with `npx skills add y0my0m/esp32-s3-development-skill`. Otherwise determine the skill installation location supported by this agent and this machine. If you are unsure, check the agent's current official documentation. Keep the skill folder named `esp32-s3-development`, and copy its `SKILL.md`, `references/`, and `scripts/` together so links and helper scripts work. Use a personal location if the user wants it available across projects, or a project-local location if they want it only in the current repository.

Before changing files, check whether that destination already has an `esp32-s3-development` skill. Do not overwrite an existing skill without showing me the difference and asking first. During installation, only download/copy the skill files; do not run the esptool probe, connect to hardware, or download the documentation bundle. Verify that `SKILL.md` and both reference and script folders are present, then report the install path. If you cannot access this repository or write to the skill directory, give me the exact manual steps instead.
```

The repository is public, so it can be installed by any user with the Skills CLI or an agent that can access GitHub.

## Read connected-device information

Install/use the esptool version belonging to the active framework environment, identify the correct ESP32-S3 serial port, then run:

```sh
python3 scripts/inspect_esp32s3.py --port PORT --out reports/esp32s3-probe.txt
```

The probe reads chip, flash, and security summary information. It resets the device into its ROM loader and returns it to the application after each query. It never writes flash or burns eFuses. It cannot identify board wiring, module suffix, external PSRAM population, or the SDK version compiled into the running firmware; check module markings, schematics, project files, or app-level version output for those.

## Download official documentation

For example, after confirming a WROOM-1 module and a project on ESP-IDF v6.1.1:

```sh
python3 scripts/fetch_esp32s3_docs.py \
  --out docs/esp32s3-offline \
  --framework esp-idf \
  --idf-version v6.1.1 \
  --module wroom-1
```

Use the exact framework release from the project. Use `--framework arduino` or `both` for Arduino docs. The script downloads official source pages and documents; HTML snapshots do not mirror linked pages or styles. It writes a manifest with requested and resolved URLs, file sizes, and SHA-256 hashes.

## Contents

- `SKILL.md` — framework selection and core operating instructions
- `references/official-sources.md` — research workflow and official topic index
- `references/bring-up-and-diagnostics.md` — hardware and firmware troubleshooting guide
- `references/firmware-engineering.md` — implementation, review, and debugging checklist
- `references/local-source-discovery.md` — local project and board-material discovery
- `scripts/inspect_esp32s3.py` — read-only esptool hardware probe
- `scripts/fetch_esp32s3_docs.py` — versioned official documentation fetcher
- `agents/openai.yaml` — skill UI metadata
- `skills.sh.json` — skills.sh grouping metadata
