---
id: FIX-006
title: Fix the body pose helper
phase: 5
status: Planned
branch: fix/FIX-006-body-pose-default
needs: -
---

# FIX-006: Fix the body pose helper

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

`unsolve_body_pose()` in `robot/ik.py` crashes when no body height is given.

## Steps

- [ ] Write a failing test
- [ ] Import the missing default

## Done when

- [ ] The test passes

## Notes

Reproduced with a simulated robot, not on hardware.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Found during the repo review. |
