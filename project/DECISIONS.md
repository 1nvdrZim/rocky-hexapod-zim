# Decisions

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

To change a decision, add a new one that says which it replaces.

| ID | Date | Decision | Why | Decided by |
| --- | --- | --- | --- | --- |
| DEC-001 | 2026-12-29 | Test the robot as designed before adding features | Problems are easier to trace against a known baseline | 1nvdrZim |
| DEC-002 | 2026-12-29 | Run the AI on the 16 GB Windows PC, if it stays usable for other things | The brain needs about 10 GB of graphics memory. Confirm in HW-014 | 1nvdrZim |
| DEC-003 | 2026-12-29 | Every feature has an ID and its own branch, and every piece of hardware has a folder | To track all work by people and AI agents | 1nvdrZim |
| DEC-011 | 2026-12-29 | The owner controls how autonomous Rocky is, with physical switches, remote controls and software settings (FT-009, HW-018). Replaces DEC-009 | Full control and flexibility. Going home by himself is one of the switches | 1nvdrZim |
| DEC-012 | 2026-12-29 | Stay in phase 0. A phase starts only when the owner says so | Everything must be planned first, and the owner sure of the budget, time and result | 1nvdrZim |
| DEC-013 | 2026-12-29 | Rocky always powers on in Manual | The owner decides when he may do more | 1nvdrZim |
| DEC-014 | 2026-12-29 | Set up, teach and train on the 16 GB laptop, then move the result to a small, quiet, always-on PC (HW-019, SW-006) | The gaming desktop is power-hungry, hot and loud | 1nvdrZim |
| DEC-015 | 2026-12-30 | Track status in Jira too, and give Claude work with the label `claude`. Details stay in this repo | One board for the owner. The label needs no extra app or subscription | 1nvdrZim |
| DEC-016 | 2026-12-31 | Buy in stages, to a monthly limit: (1) free laptop trial, (2) Pi, screen and camera, (3) one complete working leg with its power and controller, (4) the other servos, (5) safety parts | The owner spends a set amount per month and wants the Pi first, then servos. Each stage can be tested before the next is bought | 1nvdrZim |
| DEC-017 | 2026-12-31 | Close phase 0 on 2026-12-31 at 10 pm. Phase 1 is the AI on the laptop | The plan is settled, and phase 1 costs nothing | 1nvdrZim |
| DEC-004 | 2026-12-31 | Do safety fixes (phase 6) after the baseline test and before the AI drives | The software emergency stop does not end a move in progress | 1nvdrZim |
| DEC-005 | 2026-12-31 | Start detection with YOLOX-S | Free license, 80 everyday objects, runs in software the brain already uses | 1nvdrZim |
| DEC-006 | 2026-12-31 | Start with a small USB microphone | No wiring, and it can be tested on a PC first | 1nvdrZim |
| DEC-008 | 2026-12-31 | Sleep, low battery and going home run on the robot, never in the AI | They must work when the brain PC is off or out of reach | 1nvdrZim |
| DEC-010 | 2026-12-31 | Hand charging first. Automatic charging only after a battery safety review | The planned LiPo must not charge unattended | 1nvdrZim |
| DEC-018 | 2026-12-31 | Reorder the phases to follow the buying plan: laptop AI, head, one leg, whole robot, test, safety, then the AI drives | The owner asked for phases that match the new goals. Safety still comes before the AI drives | 1nvdrZim |
| DEC-019 | 2026-12-31 | Play Rocky's voice from the laptop for now. Decide on a robot speaker (HW-013) in phase 7 | Costs nothing, and the choice can wait until he is walking | 1nvdrZim |
| DEC-020 | 2026-12-31 | Close phase 0 now rather than at 10 pm, and run phase 1 as four two-week sprints, with the AI almost ready by March 1, 2027 ([SPRINTS.md](SPRINTS.md)). Object detection moves from phase 7 to phase 1 | The AI should be waiting when the first parts arrive | 1nvdrZim |

## Withdrawn or replaced

Nothing is waiting for approval.

| ID | Proposal | Why |
| --- | --- | --- |
| DEC-007 | Withdrawn: move the brain to the Linux server | The audit found a 6 GB card, and the brain needs about 10 GB free |
| DEC-009 | Replaced by DEC-011 | |

## Open

- What should Rocky detect first: people, pets or particular objects?
- When to buy the always-on PC (HW-019). Not before the laptop trial.
