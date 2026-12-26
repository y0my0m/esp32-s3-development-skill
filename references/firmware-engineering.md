# Firmware implementation, review, and debugging

Use these checks for code-level ESP32-S3 work. Keep the user's framework, release, existing APIs, and project conventions intact.

## Pick the work mode

- **Implement:** make the requested behavior fit the project's task model, drivers, configuration, and error-handling style.
- **Review:** lead with actionable findings and file/line locations, sorted by severity. Explain impact and a concrete repair.
- **Debug:** separate build, upload, boot, initialization, runtime, sleep/wake, radio, and peripheral failures. Find the earliest bad event and inspect evidence before changing multiple subsystems.
- **Bring-up:** establish board/module identity, power, serial path, pin ownership, and peripheral wiring before writing hardware-dependent code.

Ask for a detail only when the missing information affects a specific hardware or API decision and cannot be recovered from project files, logs, board documents, or a safe read-only probe. Continue independent inspection while an answer is pending.

## Implementation checks

- Make task ownership, shared-state synchronization, queue/event flow, priority, stack needs, and timeout behavior clear before adding concurrent paths.
- Keep interrupt handlers short. Use only APIs allowed in the current context and defer lengthy work to a task.
- Check ESP-IDF return values, handle partial initialization, and release registered handlers, driver resources, buffers, or locks on failure paths.
- Keep buffer lifetime and ownership explicit across tasks, callbacks, DMA, and asynchronous transfers. Check alignment and memory capabilities against the exact peripheral driver.
- Initialize subsystems in a deterministic order. For Wi-Fi/BLE, inspect NVS, netif/event-loop setup, stack and handler registration, start/connect sequencing, disconnect handling, and retry backoff.
- Keep logs useful: include state transitions, error codes, retry counts, and timing on relevant paths. Avoid hiding useful application diagnostics while reducing unrelated library noise.
- Treat an on-device serial console as an explicit product interface. Add or use one only when the user asks or the project already defines it; document framing, acknowledgements, timeouts, command bounds, and authorization for commands with side effects. A USB serial port by itself is not proof that a command protocol exists.
- For displays, verify controller, interface, resolution, pixel format, byte order, stride, and framebuffer/flush ownership before changing rendering code. Check the project's LVGL version when present.

## Review checks

- Check ISR/task-context correctness, blocking calls, deadlock paths, timeout values, and watchdog exposure.
- Check heap/stack pressure, allocation churn, DMA memory requirements, and use-after-free risks for buffers passed outside the current function.
- Check error propagation, resource cleanup, repeated init/deinit behavior, and duplicate event-handler registration.
- Compare pin/peripheral use with board wiring and `sdkconfig`; find conflicts that a source-only pin table may miss.
- Confirm partition layout, application size, NVS/storage needs, OTA slots, and flash capacity before changing storage configuration.
- Check logs for enough information to distinguish a state transition from a failure, without exposing credentials, device secrets, or private keys.

## Debugging evidence

Capture the complete serial log through the failure, reset reason, exact firmware build/ELF, target, framework release, relevant `sdkconfig`, partition table, and reproduction steps. Decode panic/backtrace output with the ELF from the same build. For hardware-facing faults, include board/module revision, pin map, voltage levels, power source, attached components, and the selected USB/UART path.

Use targeted counters or state logs to test a failure model. Change one subsystem at a time, preserve the raw output, and report what remains unverified on hardware. Do not claim a build, flash, or runtime result without its observed output.

## Dependency compatibility

When the project combines ESP-IDF with ESP-ADF, ESP-SR, display stacks, or other managed components, inspect exact versions/tags and local manifests or lock files. Verify compatibility from the project's declared constraints and official version matrix/release notes for the actual combination. Do not require unrelated frameworks or compatibility reports when the project does not use them, and do not assume two `latest` releases work together.

When evidence cannot be established from project files or current official sources, state the gap and ask only for the decision or artifact that resolves it. A successful build is useful evidence, but keep its exact version/configuration attached to the result.
