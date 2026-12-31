---
id: HW-014
title: AI computer
phase: 1
status: Active
branch: -
needs: -
---

# HW-014: AI computer

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

The PC that runs Rocky's brain. The robot still walks and can be driven without it.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| Windows PC with an NVIDIA GPU | 1 | About 10 GB of free GPU memory; 16 GB total chosen |
| Free RAM | about 8 GB | For the brain and the model server |

## Instructions

1. Record free GPU memory with normal programs open.
2. Start the brain, then record it again.
3. Try everyday use alongside it, then a game or video editor, and note any slowdown.
4. Set the PC not to sleep while the robot uses it.

## Done when

- [ ] The check in the [laptop trial](../../software/SW-005-ai-brain-install/LAPTOP-TRIAL.md) shows no `KO`
- [ ] The limits for using the PC at the same time are written down here

## Notes

A 16 GB card should leave about 6 GB while Rocky runs. Everyday use should fit, but games, video editing and AI training will compete for the same card. A second PC with an 8 GB card can't hold the whole brain. It could later run the object detector or a small training job, but the brain can't split work across PCs today.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | 1nvdrZim | Chose the 16 GB laptop, as long as it stays usable while Rocky runs. |
| 2026-12-29 | Claude | Worked out the memory budget from the code: about 10 GB for the brain. Not measured yet. |
| 2026-12-29 | 1nvdrZim | Asked whether Rocky can run on its own from a dedicated GPU in a server. |
| 2026-12-29 | Claude | Checked the code: a dedicated Windows server with a 12 GB card fits the original setup. It still needs auto-start, and a mic on the robot. Added as a later idea. Not tested. |
| 2026-12-29 | 1nvdrZim | Confirmed the server has a 12 GB card and runs Linux. |
| 2026-12-29 | Claude | The server's card has 6 GB, not 12, so the 16 GB PC stays the brain's home. |
| 2026-12-31 | Claude | Status: Planned to Active. Measured during the laptop trial. |
