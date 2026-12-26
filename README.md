# ESP32-S3 Development skill

A portable Codex skill for developing, debugging, and reviewing firmware and board integrations for Espressif ESP32-S3 hardware.

It supports ESP-IDF, Arduino-ESP32, and existing PlatformIO/component workflows. When the project does not reveal the framework, it asks whether to use ESP-IDF or Arduino before framework-dependent changes.

## Features

- Researches current, target-specific Espressif documentation and searches local SDK/examples.
- Checks the exact board/module and warns about S3 pin, USB, flash, PSRAM, and boot-strap differences.
- Includes read-only esptool discovery for silicon revision/features, SPI flash identification, and security summary.
- Can download a version-labeled offline bundle of official S3, ESP-IDF/Arduino, esptool, errata, and confirmed module docs. A manifest records source URLs and SHA-256 hashes.

## Install for Codex

Clone this repository, then copy the skill files into a named folder in your Codex skills directory:

```sh
mkdir -p ~/.codex/skills/esp32-s3-development
cp SKILL.md ~/.codex/skills/esp32-s3-development/
cp -R agents references scripts ~/.codex/skills/esp32-s3-development/
```

Use `$esp32-s3-development`, or let Codex select it for a relevant task.

## Install for Claude Code

Claude Code discovers personal skills under `~/.claude/skills/<skill-name>/SKILL.md` and project skills under `.claude/skills/<skill-name>/SKILL.md`. From the cloned repository root, install it for your user:

```sh
mkdir -p ~/.claude/skills/esp32-s3-development
cp SKILL.md ~/.claude/skills/esp32-s3-development/
cp -R agents references scripts ~/.claude/skills/esp32-s3-development/
```

For only the current project, copy those files to `.claude/skills/esp32-s3-development/` instead. In Claude Code, invoke it with `/esp32-s3-development` or let Claude select it when relevant. See [Claude Code Skills](https://code.claude.com/docs/en/skills) for current behavior.

## Install with another agent

Copy this prompt into an agent that can access files and install skills on your machine:

```text
Install the ESP32-S3 Development skill from this repository:
https://github.com/y0my0m/esp32-s3-development-skill

Use the skill installation location supported by this agent. Keep the skill folder named `esp32-s3-development`, and copy its `SKILL.md`, `references/`, and `scripts/` together so the links and helper scripts work. If the agent is Codex, use `~/.codex/skills/esp32-s3-development/`. If it is Claude Code, use `~/.claude/skills/esp32-s3-development/` for a personal install or `.claude/skills/esp32-s3-development/` for this project.

Before changing files, check whether that destination already has an `esp32-s3-development` skill. Do not overwrite an existing skill without showing me the difference and asking first. During installation, only download/copy the skill files; do not run the esptool probe, connect to hardware, or download the documentation bundle. Verify that `SKILL.md` and both reference and script folders are present, then report the install path. If you cannot access this repository or write to the skill directory, give me the exact manual steps instead.
```

The repository must be accessible to the agent's GitHub account. If it is private, grant access or make it public before using the prompt with another user.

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
- `references/local-source-discovery.md` — local project and board-material discovery
- `scripts/inspect_esp32s3.py` — read-only esptool hardware probe
- `scripts/fetch_esp32s3_docs.py` — versioned official documentation fetcher
- `agents/openai.yaml` — skill UI metadata
