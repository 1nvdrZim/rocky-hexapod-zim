---
id: FIX-002
title: Emergency stop clears the standing state
phase: 6
status: Planned
branch: fix/FIX-002-estop-clears-standing
needs: -
---

# FIX-002: Emergency stop clears the standing state

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

After a stop the program still believes the robot is standing, so re-arming commands a full standing pose at once.

## Steps

- [ ] Write a test for stop, then re-arm
- [ ] Clear the standing state on stop
- [ ] Test on the stand

## Done when

- [ ] Re-arming moves nothing until someone asks the robot to stand

## Notes

Reproduced with a simulated robot, not on hardware.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Found during the repo review. |
