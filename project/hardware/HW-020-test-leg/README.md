---
id: HW-020
title: Test leg
phase: 3
status: Planned
branch: -
needs: HW-005, SW-001, SW-002
---

# HW-020: Test leg

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

One complete leg, working on the bench. It proves the servos, the print and the wiring before the other servos are bought.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| Servo, horn and bearing | 3 of each | See HW-002. The fourth servo in the pack is the spare |
| Printed leg | 1 set | One coxa, femur, tibia and foot cap, and the hip pocket test piece (HW-001) |
| Power and controller | 1 set | HW-003, HW-004 and HW-005 |

## Instructions

1. Measure a servo against the sizes in HW-002 before printing the leg.
2. Print the hip pocket test piece and one leg. Fit the servos and bearings, with the horns loose.
3. Measure 6.0 V from the converter before connecting a servo.
4. Clamp the hip down and keep hands clear. Test one servo at a time with `calibration/bringup.py check`.
5. If it isn't a DS3218MG, measure its angle scale (guide 05, step 2).
6. Center the servos, fix the horns, then move each joint slowly through its range.

## Done when

- [ ] The three joints move through their range without rubbing, stalling or getting hot
- [ ] The angle scale is confirmed for this servo
- [ ] The owner approves buying the other servos

## Notes

The calibration tools are written for a full robot. Moving a single leg has not been tried.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-31 | Claude | Created the item. |
