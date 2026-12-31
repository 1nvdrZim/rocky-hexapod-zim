---
id: HW-003
title: Battery and charging
phase: 3
status: Planned
branch: -
needs: -
---

# HW-003: Battery and charging

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

The LiPo battery powers the servos. It is the part that can start a fire, so the charging rules come first.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| 3S LiPo, 2200 mAh | 1 | XT60 plug, 20C or higher |
| Balance charger | 1 | Supports 3S LiPo |
| LiPo-safe bag | 1 | Large enough for the pack |
| Voltage alarm | 1 | BX100 type, fits the balance plug |

## Instructions

1. Inspect the pack when it arrives. Don't use one that is swollen, dented or torn.
2. Charge it on the balance setting, in the bag, on a hard surface. Never leave it unattended.
3. Plug the alarm into the balance connector whenever the robot is on.
4. Unplug the battery after every session.
5. Store it part charged, using the charger's storage mode if it has one.

## Done when

- [ ] The pack is fully charged and all three cells read about 4.2 V
- [ ] The voltage alarm works

## Notes

The robot's code does not watch the battery. The alarm is the only warning.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
