# Decisions

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

To change a decision, add a new one that says which it replaces.

| ID | Date | Decision | Why | Decided by |
| --- | --- | --- | --- | --- |
| DEC-001 | 2026-12-29 | Test the robot as designed before adding features | Problems are easier to trace against a known baseline | 1nvdrZim |
| DEC-002 | 2026-12-29 | Run the AI on the 16 GB Windows PC, if it stays usable for other things | The brain needs about 10 GB of graphics memory. Confirm in HW-014 | 1nvdrZim |
| DEC-003 | 2026-12-29 | Every feature has an ID and its own branch, and every piece of hardware has a folder | To track all work by people and AI agents | 1nvdrZim |

## Proposed, waiting for approval

| ID | Proposal | Why |
| --- | --- | --- |
| DEC-004 | Do safety fixes (phase 5) after the baseline test and before the AI drives | The software emergency stop does not end a move in progress |
| DEC-005 | Start detection with YOLOX-S | Free license, 80 everyday objects, runs in software the brain already uses |
| DEC-006 | Start with a small USB microphone | No wiring, and it can be tested on a PC first |
| DEC-007 | Withdrawn: move the brain to the Linux server | The audit found a 6 GB card, and the brain needs about 10 GB free |
| DEC-008 | Sleep, low battery and going home run on the robot, never in the AI | They must work when the brain PC is off or out of reach |
| DEC-009 | A person still hands control to the AI. One exception: a "go home" mode the owner can switch on or off, limited to slow walking to the hub, with a time limit, the distance sensor working, and every stop button active | Lets Rocky save himself without giving the AI free movement |
| DEC-010 | Hand charging first. Automatic charging only after a battery safety review | The planned LiPo must not charge unattended |

## Open

- What should Rocky detect first: people, pets or particular objects?
- Should Rocky's voice come from the robot or the PC?
- Is always-on Rocky worth a 12 GB or larger card in another PC (FT-006)?
