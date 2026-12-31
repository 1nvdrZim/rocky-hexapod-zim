---
id: HW-013
title: Speaker
phase: 7
status: Planned
branch: -
needs: SW-005
---

# HW-013: Speaker

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Plays Rocky's voice. Start with the PC's own speakers.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| Bluetooth speaker | optional | Small enough to ride on the robot |

## Instructions

1. Use the PC's speakers first, with `--voice-out pc`.
2. Only then decide whether the voice should come from the robot.

## Done when

- [ ] Rocky's voice is clear from across the room

## Notes

The author's Pi 3B+ Bluetooth crashed with a speaker and a gamepad connected together.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
| 2026-12-31 | 1nvdrZim | Decided: the laptop plays his voice for now, and the robot speaker is decided in phase 7 (DEC-019). |
