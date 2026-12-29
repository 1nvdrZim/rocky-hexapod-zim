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
| DEC-007 | Start on the 16 GB PC, then move the brain to the Linux server (FT-006) once the robot has its own microphone | The PC has a microphone, speakers and Windows for the first tests. The server can stay on and leaves the PC free |

## Open

- What should Rocky detect first: people, pets or particular objects?
- Should Rocky's voice come from the robot or the PC?
- Should the AI run on the server only, replacing DEC-002 and DEC-007? Wait for the server audit (FT-006). If yes, the robot's microphone and speaker are needed before phase 6.
