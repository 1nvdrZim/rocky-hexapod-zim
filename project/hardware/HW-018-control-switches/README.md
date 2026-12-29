---
id: HW-018
title: Control switches
phase: 5
status: Planned
branch: -
needs: HW-004, HW-006, FT-009
---

# HW-018: Control switches

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Physical switches on the robot, so the owner can limit Rocky by hand without a phone, PC or wifi.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| Main power switch | 1 | Already part of HW-004. Cuts the servos, not the Pi, which has its own power bank |
| Mode switch, 3 positions | 1 | On-off-on. Off, manual, or "use the level set in software" |
| Mic and camera switch | 1 | Tells the Pi to stop both. Pulling the USB mic is the certain way |
| Wireless power cut (optional) | 1 | Receiver rated for the full battery current, with its own key fob |

## Instructions

1. Connect the mode switch to two free Pi pins and ground, for example GPIO17 and GPIO22. Use 3.3 V logic only, never battery voltage.
2. Connect the mic and camera switch to another free pin, for example GPIO23.
3. Mount them where a hand can reach without touching the legs.
4. If the wireless power cut is wanted, put it after the fuse and in line with the main switch.

## Done when

- [ ] Each switch works with wifi and the AI off
- [ ] The software can't override a switch
- [ ] A broken or unplugged mode switch means manual, not autonomous

## Notes

Cutting servo power makes a standing robot drop. The normal stop should freeze the legs first, and the power cut is the last resort.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item. |
