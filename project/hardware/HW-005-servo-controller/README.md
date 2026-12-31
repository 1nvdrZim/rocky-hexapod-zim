---
id: HW-005
title: Servo controller
phase: 3
status: Planned
branch: -
needs: HW-004
---

# HW-005: Servo controller

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

The ESP32 takes commands from the Raspberry Pi and drives the servos through two PCA9685 boards.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| ESP32 DevKit | 1 | ESP32-WROOM-32, not S3 or C3 |
| PCA9685 board | 2 | 16 channels |
| USB data cable | 1 | Fits the ESP32 board; not charge-only |

## Instructions

1. Bridge the `A0` pad on the second PCA9685 so its address is 0x41.
2. Connect both boards to the ESP32: SDA to GPIO21, SCL to GPIO22, VCC to 3.3 V, GND to GND.
3. Bring 6 V to each board's `V+` terminal, never to VCC.
4. Plug in the servos: left legs on 0x40, right legs on 0x41. Leg 1 uses channels 0 to 2, leg 2 uses 4 to 6, leg 3 uses 8 to 10, in the order coxa, femur, tibia.
5. Check that every ground wire faces the GND row.

## Done when

- [ ] Grounds are continuous between battery, converters, ESP32 and both boards
- [ ] Both boards power up

## Notes

Full tables are in [wiring](../../../docs/wiring.md).

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
