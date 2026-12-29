---
id: HW-002
title: Leg servos and joints
phase: 2
status: Planned
branch: -
needs: HW-001
---

# HW-002: Leg servos and joints

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Eighteen servos move the six legs: a hip, knee and ankle on each.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| DS3218MG servo | 18 plus spares | **180-degree** version, not 270 |
| Round 25T horn | 18 plus spares | 20 mm across, 21 mm at most, 14 mm hole spacing |
| 695ZZ bearing | 18 | 5 x 13 x 4 mm, no flange |
| Servo extension cable, 15 cm | 6 | One per tibia |
| Servo tester | optional | The ESP32 can test the servos instead |

## Instructions

1. Test one leg first. The author has not yet proven this servo in the knee.
2. Check each servo turns both ways without noise.
3. Fit the hip servos upside down, from under the plate.
4. Fit the bearings and M5 pivot screws.
5. **Leave the horns loose.** They are only screwed on in phase 3, when the software holds each servo at its center (SW-003).
6. Leave slack in the cables at every joint. Details: [guide 01](../../../docs/guides/robot/01-print-and-assemble.md).

## Done when

- [ ] All 18 servos are mounted and labeled by leg and joint
- [ ] Every leg moves freely by hand
- [ ] No cable pulls at full reach

## Notes

Leg names, seen from above with the screen forward: L1, L2, L3 on the left from front to rear, and R1, R2, R3 on the right.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
