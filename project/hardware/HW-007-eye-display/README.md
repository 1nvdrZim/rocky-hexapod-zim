---
id: HW-007
title: Eye display
phase: 2
status: Planned
branch: -
needs: HW-006
---

# HW-007: Eye display

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

The round screen that shows Rocky's eye.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| GC9A01 round display | 1 | 1.28 inch, 240 x 240, SPI, no touch, accepts 3.3 V |

## Instructions

1. Turn the Pi off.
2. Connect SCLK to GPIO11, MOSI to GPIO10, CS to GPIO8, DC to GPIO25, RST to GPIO27, BL to GPIO18, plus 3.3 V and GND.
3. Push the display into the front pocket with its ribbon at the side, then fit the screen plug.

## Done when

- [ ] The eye appears a few seconds after boot

## Notes

The backlight uses GPIO18, which bare I2S microphones also need. See HW-012.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
