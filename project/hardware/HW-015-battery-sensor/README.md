---
id: HW-015
title: Battery sensor
phase: 6
status: Planned
branch: -
needs: HW-004, HW-006, SW-004
---

# HW-015: Battery sensor

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Lets the Pi read the main battery's voltage. Nothing on the robot measures it today, so Rocky can't know when he is tired.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| Voltage sensor module, I2C | 1 | Safe for 12.6 V input, works at 3.3 V, address other than 0x29 |

## Instructions

1. Choose a module and check its voltage limits.
2. Connect it after the fuse. It shares the I2C pins with the distance sensor (HW-011), so the shutdown button can't be fitted.
3. Compare its reading with the multimeter at three charge levels.

## Done when

- [ ] Readings are within 0.1 V of the multimeter
- [ ] Voltage is logged while standing, walking and lying down

## Notes

Not on the build list yet. Voltage dips while the servos work, so judge the battery at rest or on an average. Use the run time measured in SW-004. The Pi's own power bank is not measured by this.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item. |
