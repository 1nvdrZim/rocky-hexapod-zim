---
id: HW-002
title: Leg servos and joints
phase: 4
status: Planned
branch: -
needs: HW-001, HW-020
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

1. Test one leg first (HW-020). The author has not yet proven this servo in the knee.
2. Check each servo turns both ways without noise.
3. Fit the hip servos upside down, from under the plate.
4. Fit the bearings and M5 pivot screws.
5. **Leave the horns loose.** They are only screwed on during calibration, when the software holds each servo at its center (SW-003).
6. Leave slack in the cables at every joint. Details: [guide 01](../../../docs/guides/robot/01-print-and-assemble.md).

## If the DS3218MG 180 is sold out

From listings and the code. None of these has been tested in Rocky.

| Order | Servo | What changes |
| --- | --- | --- |
| 1 | DS3218 180 under another brand, such as Miuzei or HOOYIJ | Nothing planned. Still measure one |
| 2 | DS3225MG, 180-degree version | Same listed case size and 25T spline. Measure its scale |
| 3 | DS3218 or DS3225, **270-degree** version | The scale must change in both the firmware (`CMIN`, `CMAX`) and `robot/config.py` (`_FW_SCALE_PER_90DEG`): about 137 counts per 90 degrees instead of 196, to be measured. Steps are about 1.4 times coarser |

Avoid MG996R and continuous-rotation servos. Use one model and angle on all 18 joints.

**Before buying 18**, buy enough for one leg and measure: case 40 x 20 mm, case bottom to underside of the tabs 27.5 mm, case bottom to top of the horn 47.5 mm. The body generator can change these heights (`DS3218` in `body/cad/params.py`), but then the base and legs must be printed again.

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
| 2026-12-31 | 1nvdrZim | Reported that DS3218MG servos are hard to find in stock and asked for alternatives. |
| 2026-12-31 | Claude | Listed alternatives from shop listings, and checked in the code what each would change. Nothing bought or tested. |
