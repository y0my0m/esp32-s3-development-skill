# Find local ESP32-S3 source material

Use local artifacts to ground board wiring and reproduce the user's existing setup. Do not assume a standard DevKit pinout for clones or custom boards.

## Find project and hardware identity

Start with a targeted inventory, for example:

```sh
rg --files -g 'AGENTS.md' -g 'CMakeLists.txt' -g 'idf_component.yml' -g 'sdkconfig*' \
  -g 'platformio.ini' -g 'boards.txt' -g '*.ino' -g '*.pdf' -g '*.kicad_sch' \
  -g '*.sch' -g '*.md' -g '*.yaml' -g '*.yml'
```

Then inspect the files that establish framework, target, board revision, module marking, electrical wiring, and active configuration. Search for the module's full name (for example a WROOM variant), `ESP32-S3`, `PSRAM`, `USB`, schematic connector names, and silkscreen pin labels. If a tool-produced board report exists, check when and from which port it was captured.

## Useful local artifacts

- Board maker README, schematic, BOM, pinout, revision notes, and power tree: use for board-specific routing and supply design. Resolve disagreements in favor of the matching revision schematic plus measured behavior.
- Module and SoC datasheets: use for integrated memory variant, package pins, electrical limits, antenna configuration, and boot straps.
- Technical Reference Manual: use when target-specific register/peripheral behavior is not covered by the programming guide.
- ESP-IDF or Arduino-ESP32 tree: identify its exact release/commit and inspect target-specific docs, examples, component manifests, and source. Do not assume a checkout named `master` equals a released version.
- esptool source/install: confirm the installed CLI syntax and version. Frameworks can bundle a different version than the shell's global executable.
- Chip errata and hardware-design guidelines: compare the affected chip revision and board design with the current official publication.

## Search large SDKs efficiently

Search the local source for the exact function, config symbol, sample name, error string, and `esp32s3` target annotation. Inspect the closest example plus its README and component metadata. Avoid dumping an entire SDK into the answer; cite the relevant file or official page and summarize the applicable behavior.

## Handle uncertainty

Keep chip facts, module facts, and board facts separate. A SoC probe can identify chip revision/features and flash characteristics; it cannot prove module SKU, external memory presence, board connector wiring, supply voltage, or the app's SDK version. Confirm those using markings, schematic/BOM, project config, and app-reported version. If two credible local sources conflict, say what is unresolved and seek the board revision or measurement needed to settle it.
