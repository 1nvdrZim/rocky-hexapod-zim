---
id: SW-003
title: Center the servos and calibrate
phase: 3
status: Planned
branch: -
needs: HW-002, SW-001, SW-002
---

# SW-003: Center the servos and calibrate

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Fix every horn at its true center and teach the robot its real joint limits. This finishes the hardware build.

## Steps

- [ ] Put the robot on its stand, legs in the air
- [ ] `bringup.py check`: every servo answers, one at a time
- [ ] `bringup.py center`: screw the horns on for coxa, femur, then tibia
- [ ] `bringup.py directions`, then `trim_servo.py`
- [ ] `bringup.py limits` with foot caps and cables fitted
- [ ] `bringup.py stand`: on the stand first, then on the floor
- [ ] Save the calibrated `robot/config.py` in git

## Done when

- [ ] The robot stands level with all six feet down
- [ ] The config shows no limit warnings

## Notes

Follow [guide 05](../../../docs/guides/robot/05-calibration.md) in order.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
