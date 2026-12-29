---
id: FT-007
title: Sleep and low battery
phase: 5
status: Planned
branch: ft/FT-007-sleep-and-low-battery
needs: HW-015, FIX-001, FIX-004
---

# FT-007: Sleep and low battery

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Rocky lies down and sleeps when told to, when nothing is happening, or when his battery is low. This runs on the robot, so it works with no AI, PC or wifi.

## Steps

- [ ] Start the robot program at power-on, without moving
- [ ] Add a sleep state: lie down safely, relax the servos, close the eye
- [ ] Wake from the phone page, the gamepad or the AI
- [ ] Sleep after a quiet time the owner can set
- [ ] Warn at a first battery level, then lie down and sleep at a second
- [ ] Show the battery and sleep state on the web page
- [ ] Show a clear "no AI connected" state, still drivable by phone

## Done when

- [ ] With wifi and the AI off, a simulated low battery makes him lie down safely
- [ ] He never stands up by himself after a low-battery sleep
- [ ] Every wake method works

## Notes

The voltage alarm (HW-003) stays fitted as a second warning. Battery levels are set from real measurements, not guessed.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item. |
| 2026-12-29 | 1nvdrZim | Asked for Rocky to be switched on and off at will, and to go to sleep by himself. |
| 2026-12-29 | Claude | Checked the code: no battery sensing or sleep mode exists yet. Wrote the first plan. |
