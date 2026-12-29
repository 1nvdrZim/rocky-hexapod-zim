---
id: FIX-004
title: Sit down without a jump
phase: 5
status: Planned
branch: fix/FIX-004-sit-down-jump
needs: -
---

# FIX-004: Sit down without a jump

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Sitting down from a raised or lowered body starts with a sudden jump of up to about 20 degrees in a joint.

## Steps

- [ ] Write a test for sitting from each body height
- [ ] Start the move from the real current pose

## Done when

- [ ] No joint jumps at the start of a sit-down

## Notes

Reproduced with a simulated robot, not on hardware.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Found during the repo review. |
