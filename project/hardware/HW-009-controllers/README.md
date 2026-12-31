---
id: HW-009
title: Controllers
phase: 4
status: Planned
branch: -
needs: HW-006, SW-002
---

# HW-009: Controllers

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Ways to drive the robot: the phone web page first, then a gamepad.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| Phone | 1 | On the same wifi as the Pi |
| USB Xbox controller | 1 | For bench tests: its cable tethers the robot |
| 8BitDo Ultimate 2C | optional | Bluetooth version, used by the author |

## Instructions

1. Open the Pi's page on port 8000 on the phone.
2. Plug the Xbox controller into the Pi and check each button on the `/mapping` page.
3. Write down any button that does not match.

## Done when

- [ ] Stand, sit, walk and stop work from the phone
- [ ] The gamepad's stop button works

## Notes

The Xbox controller is untested. From the code, LT and RT will do nothing, and unplugging it makes the robot lie down.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
