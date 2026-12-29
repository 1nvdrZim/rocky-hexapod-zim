---
id: FIX-001
title: Emergency stop ends moves in progress
phase: 5
status: Planned
branch: fix/FIX-001-estop-stops-moves
needs: -
---

# FIX-001: Emergency stop ends moves in progress

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Today a stop pressed during a wave, stand or sit does not end that move, which can carry on for up to about 3 seconds.

## Steps

- [ ] Write tests that press stop during stand, sit and each emote
- [ ] Make every timed move check for a stop
- [ ] Test on the stand

## Done when

- [ ] Servo commands end within 0.1 s of a stop, in every move

## Notes

Reproduced with a simulated robot, not on hardware.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Found during the repo review. |
