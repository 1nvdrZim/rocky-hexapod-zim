---
id: SW-004
title: Test the robot software as is
phase: 5
status: Planned
branch: -
needs: SW-003, HW-009
---

# SW-004: Test the robot software as is

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Prove the original software works on this robot before changing it. The results are the baseline for every later change.

## Steps

- [ ] On the stand: stand, sit, each gait and each emote
- [ ] On the stand: test ESTOP at rest, while walking and during an emote
- [ ] Record the servo rail voltage while walking
- [ ] On the floor: stand, walk, turn and sit, with a hand near the power switch
- [ ] Run for 10 minutes and check servo and converter temperature
- [ ] Save short videos and list every problem as a new FIX item

## Done when

- [ ] The robot walks, turns and sits from the phone
- [ ] Every test has a result written below
- [ ] Every problem found has an ID

## Notes

Until FIX-001 is done, **the power switch is the real emergency stop**. The software stop does not end a move already in progress.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
