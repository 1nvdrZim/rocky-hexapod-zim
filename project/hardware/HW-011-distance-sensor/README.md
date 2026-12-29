---
id: HW-011
title: Front distance sensor
phase: 5
status: Planned
branch: -
needs: HW-006, SW-004
---

# HW-011: Front distance sensor

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Stops the robot walking forward into things. The code already supports it, but it has never been tested on real hardware.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| VL53L1X breakout | 1 | Accepts 3.3 V, I2C address 0x29 |

## Instructions

1. Turn the Pi off. Connect SDA to pin 3, SCL to pin 5, plus 3.3 V and GND.
2. Turn on I2C on the Pi and install `adafruit-circuitpython-vl53l1x` in its Python environment.
3. Mount it under the front of the body, tilted slightly up.
4. Run `diagnostics/tof_diag.py` from the robot folder on the Pi.

## Done when

- [ ] Readings match a tape measure at 20, 50 and 100 cm
- [ ] Rocky's own forward walk stops before a box
- [ ] Unplugging the sensor is noticed

## Notes

Not on the build list yet. It only limits moves made by the AI, not by a person driving. Without a sensor the code does not block walking.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
