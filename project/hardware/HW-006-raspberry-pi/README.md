---
id: HW-006
title: Raspberry Pi and its power
phase: 2
status: Planned
branch: -
needs: -
---

# HW-006: Raspberry Pi and its power

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

The robot's main computer: walking, web page, camera and eye. It runs from its own USB power bank.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| Raspberry Pi 3B+ | 1 | This model is the one the author tested |
| microSD card | 1 | 32 GB or more |
| USB power bank | 1 | 2.4 A or more, small enough for the body |
| Micro-USB cable | 1 | Short, for power |
| Shutdown button | optional | Between GPIO3 and GND |

## Instructions

1. Check that the power bank and Pi fit inside the printed body.
2. Design and print mounts: the body has none for electronics.
3. Connect the Pi to the ESP32 with the USB data cable.
4. Software is installed in SW-002.

## Done when

- [ ] The Pi boots from the power bank
- [ ] No low-voltage warnings with camera and screen running
- [ ] Everything is mounted and cannot touch bare metal

## Notes

The shutdown button uses the same pin as the distance sensor's clock (HW-011). Plan to fit only one of them.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
