---
name: android-device-hub
description: Inspect Android devices and manage emulator sessions using android emulator and adb in Codex.
---

# Android devices
Read android-cli and its references/interact.md. Use adb devices -l and android emulator --help to identify devices and available AVD operations. Select the intended serial with adb -s. Distinguish physical devices from emulators. Start only the requested emulator and verify boot completion before interaction. Use adb -s SERIAL exec-out screencap -p for a requested screenshot in the workspace. Use android sidecar run device-hub only when live mirroring is requested and available. Avoid exposing the service on the network. Stop only sessions you started or the user explicitly identified. Require explicit direction before deleting an AVD or wiping data.
