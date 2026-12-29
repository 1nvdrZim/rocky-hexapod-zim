---
id: HW-004
title: Power distribution
phase: 2
status: Planned
branch: -
needs: HW-003, HW-010
---

# HW-004: Power distribution

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Takes the battery through a fuse and a switch, then drops it to 6 V for the servos.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| XL4016 buck converter | 1 x 12 A, or 2 x 9 A | Adjustable to 6 V |
| Inline fuse | 1 | On the battery lead: 10 A for one converter, 15 A for two |
| Power switch | 1 | 20 mm round, 12 V 20 A |
| Silicone wire, XT60, 4.8 mm spade terminals, heat shrink | 1 set | 14 AWG for battery and 6 V lines |

## Instructions

1. Wire the battery plug, fuse, switch and converter input. Check polarity with the multimeter before connecting the battery.
2. With **nothing** on the output, set each converter to 6.0 V.
3. Turn off, unplug the battery, then connect the output to the servo boards' `V+` terminals.
4. With two converters, give each servo board its own. Join all grounds, but never join the two 6 V outputs.
5. Insulate every battery-voltage joint. Details: [guide 02](../../../docs/guides/robot/02-electronics.md) and [wiring](../../../docs/wiring.md).

## Done when

- [ ] Output reads 6.0 V with no load
- [ ] The switch cuts all servo power
- [ ] Nothing gets warm at rest
- [ ] The rail stays near 6 V while a few servos move

## Notes

The author used one 12 A converter and no fuse. The two-converter layout is untested on this robot. Record every measured voltage here.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
