---
id: HW-008
title: Camera
phase: 2
status: Planned
branch: -
needs: HW-006
---

# HW-008: Camera

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

The wide-angle camera for driving and for the AI.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| Waveshare IMX219-120 | 1 | Version for the Pi 3, not the Pi 5 |
| Ribbon cable | 1 | 15-pin for the Pi 3B+ |

## Instructions

1. Turn the Pi off, then connect the ribbon to the CSI port.
2. Set `camera_auto_detect=0` and `dtoverlay=imx219` in `/boot/firmware/config.txt`, then reboot.
3. Mount it behind the window under the screen.

## Done when

- [ ] The Pi's page on port 8080 shows live video
- [ ] The picture is upright and the legs only show at the edges

## Notes

The stream is 640 x 480 at 20 images a second.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
