---
id: HW-019
title: Dedicated brain PC
phase: 6
status: Idea
branch: -
needs: -
---

# HW-019: Dedicated brain PC

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

A PC that stays on and runs only Rocky's brain, so he doesn't depend on the laptop.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| NVIDIA graphics card | 1 | 12 GB or more on one card. The 12 GB RTX 3060 is the budget pick |
| Desktop PC | 1 | Full-size card slot, and a power supply with the connectors the card needs |
| RAM | 16 GB or more | About 8 GB must be free |
| SSD | 1 | About 40 GB free |

## Instructions

1. Check the owner's existing desktop first: case space, power supply, RAM and Windows version.
2. If it fits, change only the graphics card. Otherwise buy a complete used PC with the right card.
3. Run the brain on it for 24 hours.
4. Set it to start by itself after a power cut, and never to sleep.

## Done when

- [ ] `Rocky.bat --check` shows no `KO`
- [ ] 24 hours without a crash or running out of graphics memory
- [ ] Power use is measured at idle and while Rocky talks

## Notes

Windows runs the original brain unchanged. Linux needs the FT-006 changes. An always-on PC needs the robot's own microphone (HW-012) and speaker (HW-013) if it sits in another room.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item. |
| 2026-12-29 | 1nvdrZim | Asked for the cheapest dedicated PC that could stay always on. |
| 2026-12-29 | Claude | Compared options and listed what the PC must have. Nothing bought. |
