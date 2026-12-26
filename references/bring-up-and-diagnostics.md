# ESP32-S3 bring-up and diagnostics

Use this as a first-pass map. Hardware and framework versions differ, so confirm details in the schematic and the target/release documentation before making a pin, power, flash, or security change.

## Before first flash

Record these in a small project note when they are not obvious:

- Board name/revision and module shield marking (including suffix such as `N8R2` or `N16R8`).
- SoC/module revision, flash size/mode, PSRAM type/size, and board supply requirements.
- Which USB connector is the USB-UART bridge and which connects to native USB, and what each does for the exact board.
- Framework, version, target, board profile, selected port, and the existing partition/configuration files.
- Pin owner table from schematic: boot straps, flash/PSRAM, native USB, onboard LEDs, buttons, serial bridge, and attached peripherals.

Use a known-good data cable. If a device is not enumerating, change one factor at a time: cable, port, connector, host port, driver/OS permissions, reset method, then board configuration. A charge-only cable can power the board while giving no data port.

## Boot and serial upload path

ESP32-S3 development boards may offer both a USB-to-UART bridge and a native USB connection. They are different paths; the OS may expose different port names, and the firmware can change native USB behavior after startup.

When auto-reset/upload fails, check the chosen connector and port first. For manual ROM download mode, the common board procedure is hold **BOOT**, tap **RESET**, then release **BOOT**; confirm the board labels and Espressif boot-mode docs. If the device is in download mode but still cannot connect, investigate cable/driver/serial path and reset wiring before changing flash contents.

For a serial log with no text, check baud rate, console selection, USB CDC setting, UART selection, and whether firmware reaches the print call. For a log that stops during boot, capture the full reset reason and panic/backtrace. Decode using the matching framework build and tool version; keep the complete raw log.

Before opening a monitor, consider whether opening the port asserts DTR/RTS and resets the board. Use the framework monitor's supported no-reset behavior when preserving a running state matters. Identify a serial port from board/USB metadata or user confirmation; never choose the first glob match when several devices are connected.

Only send serial commands when the running firmware documents a command protocol. Confirm the port and command's side effects first. Define framing (line ending, encoding, size limit), acknowledgement/error reply, timeout, and retry behavior; do not assume any ESP32 serial console accepts arbitrary strings. Keep automated command loops bounded and monitor the response.

## Pin planning

Make a pin table with columns for GPIO, board header label, current board connection, chip special function, direction/electrical level, and conflict status. Do not choose a pin from the SoC GPIO count alone: some pins may not be routed, or may be committed to onboard hardware.

Check these known S3 constraints against the exact datasheet and module:

- GPIO0, GPIO3, GPIO45, and GPIO46 are strapping pins; external circuits can change boot sampling.
- GPIO26–32 are normally associated with SPI flash/PSRAM. On octal memory designs, GPIO33–37 may also be consumed.
- GPIO19 and GPIO20 are USB D− and D+ when native USB is routed. Reconfiguring them as GPIO can break USB functions.
- Pin numbers may be aliased to board-level names; use the board's variant definition or schematic to map them.
- Confirm voltage tolerance and external pull-up/pull-down requirements from the datasheet. ESP32-S3 GPIO is not a 5V-tolerant interface; use proper level shifting where required.

## Memory and flash

- Separate chip capability from module and board capacity. ESP32-S3 variants and modules differ; N16R8 generally describes 16 MB flash and 8 MB PSRAM, but verify the marking/datasheet for the unit in hand.
- Check the effective flash size/mode and PSRAM configuration in the build output/config, not just the board sales listing.
- Internal RAM is needed for code paths and many peripheral/DMA buffers. Check the specific driver DMA requirements and use IDF capability allocation when placement matters. PSRAM can expand buffers but does not make every allocation suitable for DMA or cache-off operations.
- `idf.py size` and runtime heap-capability reports can reveal whether memory pressure is flash, internal heap, IRAM, or PSRAM related. Read the exact build's memory map before changing linker or partition options.
- Partition changes affect where firmware and data live. Review the generated partition table, app size, OTA slots, NVS usage, and existing device data before flashing a new layout.

## Symptoms to checks

| Symptom | Check first |
| --- | --- |
| No port appears | Data-capable cable, selected USB connector, OS device list, USB-UART driver or native USB state, BOOT/RESET recovery. |
| Port appears but upload cannot sync | Correct connector/port, target is ESP32-S3, manual download-mode entry, serial monitor not holding the port, supported baud rate. |
| Flash succeeds but sketch/app has no serial output | CDC-on-boot and USB mode, UART vs native USB console, monitor port/baud, reset after first upload if required. |
| App boots inconsistently after attaching a peripheral | Strap-pin loading, rail noise/current, wiring shorts, incorrect logic voltage, GPIO conflicts. |
| PSRAM tests/configuration fail | Exact module has PSRAM, correct PSRAM bus/type/frequency settings, correct board profile, sufficient supply, no pins used by the memory interface. |
| Display/audio/SPI/DMA buffer allocation fails | Driver alignment and DMA-capability requirements, internal-memory reserve, PSRAM DMA support for that specific peripheral and IDF release. |
| Crash or watchdog reset | Full boot log, reset reason, decoded backtrace, task stack/heap use, blocking calls in callbacks, ISR/task context. Use matching ELF/map file. |
| Wi-Fi is unstable or range is poor | Antenna/module orientation, metal/enclosure/ground, supply integrity, region/channel/AP settings, Wi-Fi events and RSSI. Compare with the module antenna guidance. |
| BLE and Wi-Fi behavior changes under load | Target-supported concurrency, memory budget, event/task behavior, coexistence, power-save settings; profile before changing radio configuration. |
| New firmware no longer boots after security settings | Stop repeated writes. Identify whether secure boot, flash encryption, download restrictions, and eFuse state changed; inspect logs and exact provisioning history. |

## Security and production boundary

Secure Boot, flash encryption, key provisioning, download-mode restrictions, and eFuse programming can permanently change a device and how it can be reflashed or debugged. Distinguish a disposable development board from field hardware. For a production plan, use the matching release's complete Espressif security guide, preserve key custody, define recovery/update paths, and review each irreversible step before execution.

Do not put Wi-Fi passwords, signing keys, access tokens, or private device provisioning values into source control, logs, screenshots, or a public issue. Use the project's established secret/configuration method and scrub logs before sharing.
