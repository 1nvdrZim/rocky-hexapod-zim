---
id: HW-001
title: Printed body
phase: 4
status: Planned
branch: -
needs: -
---

# HW-001: Printed body

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

The base, shell and six legs. Print one complete leg first, because the base is the longest print and the fits need checking.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| PLA | about 2 kg at most | All rigid parts |
| TPU | under 40 g | The six foot caps |
| M5 x 12 screw | 18 | Not longer: the servo case is 14.5 mm under the head |
| M3 or self-tapping screw | 72 | Servo tabs, 2.5 mm pilot holes |
| M3 x 10 screw | 6 | Foot caps |
| Thick CA glue or epoxy | 1 | For the 3-part base |

## Instructions

1. Print one leg: a coxa from `body/stl/print/` (the `coxa_ds3218` files, not `coxa_left` or `coxa_right`), a femur, a tibia and a TPU cap.
2. Print the [test pieces](../../../body/test_pieces/CONTENTS.md): hip pocket, screen ring and clip.
3. Fit a real servo, horn and bearing. If a fit is wrong, change that clearance in the [body generator](../../../body/README.md) and print the piece again.
4. Print the other five legs. Left and right parts are different.
5. Print the base. Printers smaller than 271 x 291 mm need `base_a`, `base_b`, `base_c` and `splice`.
6. Print the shell, screen bezel, screen plug and two clips. Print the clips lying on their side.
7. Dry-fit the 3-part base, then glue it on a flat surface. Follow [guide 01](../../../docs/guides/robot/01-print-and-assemble.md).

## Print settings

The original author gives orientation, supports and tibia walls ([guide 01](../../../docs/guides/robot/01-print-and-assemble.md)), but no layer height, infill, temperature or slicer profile. These are our starting values, **not tested yet**:

| Setting | Start with |
| --- | --- |
| Nozzle and layer | 0.4 mm nozzle, 0.2 mm layers |
| Walls | 3. Tibia: 2, with 3 on the two arms at the top (author's tested setting) |
| Infill | 20% gyroid |
| Speed and temperature | The printer's standard profile for the filament |
| Scale | 100%. Change fits in the generator, not the slicer |
| Brim | Tibia and small parts |

## Done when

- [ ] The test leg moves through its whole range with no rubbing
- [ ] The base is flat and the splice plates are glued in
- [ ] The shell clicks on and comes off

## Notes

The original author has not tested the 3-part base. Record print settings, material and any changed clearances here.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
| 2026-12-30 | 1nvdrZim | First two test prints both failed. Parts, material and cause not recorded yet. |
| 2026-12-30 | Claude | Checked the test-piece files in a slicer. The clip window piece barely touches the bed as supplied: most of its underside sits 0.3 to 0.4 mm above it. The hip pocket needs supports. Not yet known if either is what failed. |
| 2026-12-30 | 1nvdrZim | Will check each file and its settings before printing. Asked whether the original author has a recommended config. |
| 2026-12-30 | Claude | Searched the original docs and code: no full print profile exists. Added starting settings, not tested. |
| 2027-01-01 | 1nvdrZim | Printed base_a. The screen frame failed near the top; the rest looks usable in the photo. |
| 2027-01-01 | Claude | Compared a photo of the failed base_a with the model. The side of the screen frame behind the ribbon notch is a leaning strip about 2.7 mm thick that stands alone until it joins the top near 90 mm. Likely cause: it was knocked or bent, so the top printed in the air. Possible repair: cut base_a at 40 mm in the slicer, print only the top, glue it on. Sliced here without supports (about 1 h), not printed. |
| 2027-01-02 | 1nvdrZim | Retrying the print tonight with a support interface filament, lower temperatures and lower speed. Plans to start the laptop AI work on January 2 or 3. |
