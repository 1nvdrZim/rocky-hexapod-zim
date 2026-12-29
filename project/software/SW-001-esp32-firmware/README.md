---
id: SW-001
title: Flash the ESP32 firmware
phase: 3
status: Planned
branch: -
needs: HW-005
---

# SW-001: Flash the ESP32 firmware

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Put the original firmware on the ESP32, unchanged.

## Steps

- [ ] Install the Arduino IDE, ESP32 board support and the Adafruit PWM Servo Driver library
- [ ] Check the channel map matches the wiring
- [ ] Flash `firmware/esp32_hexapod/esp32_hexapod.ino`
- [ ] Record the board and library versions used

## Done when

- [ ] The serial monitor shows `DBG:SETUP_OK` at 500000 baud
- [ ] Sending `A 2` returns `DBG:ALPHA_ERR`
- [ ] No servo moves at power-up

## Notes

Follow [guide 03](../../../docs/guides/robot/03-esp32-firmware.md).

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
