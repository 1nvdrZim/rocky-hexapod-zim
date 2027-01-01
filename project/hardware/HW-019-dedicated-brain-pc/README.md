---
id: HW-019
title: Dedicated brain PC
phase: 8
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
| Graphics card | 1 | NVIDIA RTX, **12 GB or more on one card**. For a small PC: low-profile, two slots wide, powered by the slot (75 W or less). Pick: **RTX A2000 12 GB**, not the 6 GB version |
| Small office PC ("SFF") | 1 | Free x16 slot with room for a two-slot low-profile card. Not a "Micro", "Mini" or "Tiny": the card doesn't fit those |
| Power supply | 1 | 250 W or more, already in the PC |
| Processor | 1 | 6 cores, Intel 8th generation or AMD Ryzen 3000 or newer, with AVX2. Windows 11 needs about this too |
| RAM | 16 GB | About 8 GB must be free. Two sticks are better than one |
| SSD | 256 GB | 40 GB free for Rocky |
| Windows 11 Pro | 1 | The original brain runs on Windows. Pro allows remote control, so it needs no screen |
| Network | 1 | Wired if possible |

## Instructions

1. **Finish the laptop trial first** (SW-005). Its memory result says whether 12 GB is enough.
2. Choose the PC. The Lenovo ThinkStation P350 SFF lists this exact card as an option, with a 380 W supply. The HP EliteDesk 800 G4 SFF is the cheaper pick: owners report the card works in it with 250 W, but HP doesn't list it.
3. Check the seller's photos for the free slot. Make sure the card comes with its **low-profile bracket**.
4. Fit the card and check `nvidia-smi`: at least 10,120 MiB must be free. If the card's memory protection (ECC) is on, turning it off frees some.
5. Leave about 10 cm of open space around the vents. Not in a closed cabinet.
6. Move the brain to it (SW-006), run it for 24 hours and record heat, noise and power.

## Done when

- [ ] `Rocky.bat --check` shows no `KO`
- [ ] 24 hours without a crash or running out of graphics memory
- [ ] It can't be heard from across a quiet room at idle
- [ ] Power use is measured at idle and while Rocky talks

## Notes

The owner wants it small, cool, quiet and always on, so the gaming desktop is ruled out: it is power-hungry, hot and loud. A used tower with an RTX 3060 12 GB is cheaper, but bigger and uses more power.

Windows runs the original brain. Linux needs the FT-006 changes. An always-on PC needs the robot's own microphone (HW-012) and speaker (HW-013) if it sits in another room.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item. |
| 2026-12-29 | 1nvdrZim | Asked for the cheapest dedicated PC that could stay always on. |
| 2026-12-29 | Claude | Compared options and listed what the PC must have. Nothing bought. |
| 2026-12-29 | 1nvdrZim | Ruled out the gaming desktop: power-hungry, hot and loud. Asked for the cheapest small, quiet PC that can stay on. |
| 2026-12-29 | Claude | Wrote minimum specs and picked a low-profile 12 GB card. Fit is from maker specs and owner reports, not tested. |
| 2027-01-01 | 1nvdrZim | Asked whether a second RTX 3070 in a stripped-down gaming desktop could run the brain. The power supply is 750 W or 850 W, to be checked. |
| 2027-01-01 | Claude | Checked the code: two 8 GB cards could work, but the language model (8.3 GB) must be split across both, and speech and the startup check only use the first card, so the code needs small changes. One 12 GB card needs no split. Not tested, nothing decided. |
