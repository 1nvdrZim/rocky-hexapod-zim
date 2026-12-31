---
id: FT-009
title: Control center
phase: 6
status: Planned
branch: ft/FT-009-control-center
needs: FIX-001, FIX-003
---

# FT-009: Control center

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

One place where the owner controls everything Rocky may do, from a phone, the gamepad or the switches on the robot. Settings are stored and enforced on the robot.

## Steps

- [ ] Add the autonomy levels below, enforced on the robot
- [ ] Add a control page to the robot's web app, protected by a password
- [ ] Add a switch for each ability: walk, turn, gestures, speak first, explore, follow, go home, camera, microphone, memory
- [ ] Add adjustable limits: speed, longest walk, distance kept from objects, quiet hours, sleep delay, battery levels
- [ ] Always start in Manual at power-on, whatever the level was before
- [ ] Show the brain's own behavior switches (`brain/features.txt`) on the same page
- [ ] Save named presets, such as "guests" or "night"
- [ ] Keep a history of level changes and of what Rocky did by himself

## Done when

- [ ] Every level and switch has a test, and is tried on the robot
- [ ] Settings survive a restart, but the level goes back to Manual
- [ ] The AI can't change its own level or limits
- [ ] Stop works at every level, from the phone, gamepad and robot

## Notes

| Level | Name | What Rocky may do |
| --- | --- | --- |
| 0 | Off | Lie down with the servos relaxed. No AI |
| 1 | Manual | Move only when the owner drives |
| 2 | Companion | Talk, look around and gesture. No walking |
| 3 | On request | Walk only to do what he was asked |
| 4 | Free | Decide by himself, within the owner's limits |

Going home to charge is a separate switch, so it can be on at any level except 0.

**Which control wins:** stop, then the robot's switches, then the software level. The most limiting one always applies. The mode switch can only lower the level, never raise it. The owner can change or switch off any other limit, including the distance sensor check.

Today the robot has two states, manual and autonomous. Its limits for the AI are fixed in `robot/autonomy.py`.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item. |
| 2026-12-29 | 1nvdrZim | Asked for full control over how autonomous Rocky is: physical switches, remote switches and software settings. |
| 2026-12-29 | Claude | Checked the existing controls and planned the levels, switches and rules. No code written. |
| 2026-12-29 | 1nvdrZim | Chose Manual as the power-on state. |
