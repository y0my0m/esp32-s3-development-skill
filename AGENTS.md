# Repository Guidelines

## Project Structure

This repository packages an agent skill, not ESP32 firmware. `SKILL.md` defines the workflow and safety guidance. `references/` contains detailed engineering, bring-up, source-discovery, and official-source notes. `scripts/` contains two Python helpers: a read-only chip probe and an Espressif documentation fetcher. `assets/` holds the README banner, and `skills.sh.json` configures the skills.sh listing. There is no dedicated test directory.

## Development and Validation

No build system or formal test suite is configured. For script changes, use Python 3 and check syntax with:

```sh
python3 -m py_compile scripts/*.py
```

Use each script’s `--help` to inspect its CLI. `scripts/fetch_esp32s3_docs.py` accesses the network and writes files to the requested output directory. `scripts/inspect_esp32s3.py` communicates with a physical device and resets it; only run it with a confirmed ESP32-S3 serial port and when interrupting the device is acceptable. Do not run either script as a generic validation step.

## Style and Naming

Keep documentation concise, actionable, and grounded in ESP32-S3-specific evidence. Preserve Markdown links and ensure examples match the scripts’ actual options. Python helpers use four-space indentation, type annotations, standard-library modules where practical, `snake_case` functions, and uppercase constants. Keep generated reports and downloaded docs out of the repository unless the change specifically calls for checked-in examples.

## Testing Guidance

There are no automated tests or coverage requirements. For documentation-only edits, review links, commands, and cross-references. For Python edits, run the syntax check above and inspect `--help`; avoid hardware or network calls unless the change requires them.

## Commits and Pull Requests

Recent commits use short imperative subjects (for example, `Add framework version and upgrade research guidance`). Follow that pattern and keep each commit focused. A pull request should describe the user-facing change, list relevant validation, and call out changes to CLI behavior or hardware effects. Include screenshots only when changing visual assets.
