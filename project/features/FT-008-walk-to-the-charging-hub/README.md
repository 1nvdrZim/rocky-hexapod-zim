---
id: FT-008
title: Walk to the charging hub
phase: 10
status: Planned
branch: ft/FT-008-walk-to-the-charging-hub
needs: FT-007, HW-011, HW-017, FIX-001, FIX-003, SW-004
---

# FT-008: Walk to the charging hub

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Rocky finds his hub, walks to it and lies down on it, using only the robot's own computers.

## Steps

- [ ] Check that the Pi can spot the marker without slowing the walking
- [ ] Stage 1: walk to a marker he can already see, in the same room
- [ ] Stage 2: turn and search the room for it
- [ ] Stage 3: come back from another room on the same floor
- [ ] Add a "go home" button on the phone page
- [ ] Give up safely: after a set time or a blocked path, lie down and send an alert

## Done when

- [ ] He reaches the hub in 9 of 10 tries in the same room, with no collisions
- [ ] Any stop ends it at once
- [ ] With the brain PC off, it still works

## Notes

Rocky has no map of the house, so finding his way between rooms is the hardest part and may need extra sensors or markers. Keep the hub away from stairs: the forward distance sensor can't see a drop. The battery must be told to go home early enough to finish the walk.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item. |
| 2026-12-29 | 1nvdrZim | Asked for Rocky to find his charging hub by himself. He lives indoors, mostly on one floor. |
| 2026-12-29 | Claude | Checked the code: no docking or marker detection exists yet. Wrote the first plan. |
