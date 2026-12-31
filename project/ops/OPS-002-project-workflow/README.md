---
id: OPS-002
title: Project workflow and tracking
phase: 0
status: Done
branch: -
needs: -
---

# OPS-002: Project workflow and tracking

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

One ID per piece of work, one folder per piece of hardware, one branch per feature, and a log of who did what.

## Steps

- [x] Write the plan, workflow and tracker
- [x] Create the first items
- [x] Owner reviews the plan and phase order
- [x] Merge the planning branch into `main`

## Done when

- [x] `python project/track.py check` passes
- [x] The owner has approved the workflow

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | 1nvdrZim | Asked for the workflow: IDs, a branch per feature, a folder per piece of hardware, and a record of all work by people and AI. |
| 2026-12-29 | Claude | Reviewed the whole repo and its tests. No code changed. |
| 2026-12-29 | Claude | Built the tracker, the plan and the first items. |
| 2026-12-29 | 1nvdrZim | Approved pushing `beginning` and merging it into `main`. |
| 2026-12-29 | Claude | Pushed `beginning` and merged it into `main`. |
| 2026-12-29 | 1nvdrZim | Happy with the plan so far, but stay in phase 0 until told to move on. |
| 2026-12-29 | Claude | Added the readiness check. Print times come from slicing every part, not from the real printer. |
| 2026-12-30 | 1nvdrZim | Asked to track the project in Jira, with some tickets assigned to Claude. |
| 2026-12-30 | Claude | Checked the options. Jira isn't connected yet, so no tickets exist. Suggested one epic per phase and one ticket per item. |
| 2026-12-30 | 1nvdrZim | Connected Jira, named the project RockyHexapod and chose the label approach. |
| 2026-12-30 | Claude | Created 12 epics and 45 tickets in Jira, with 59 blocking links, and checked them against the items here. Added the Jira rules to the workflow. |
| 2026-12-31 | 1nvdrZim | Will close phase 0 on 2026-12-31 at 10 pm. Phase 1 becomes testing the AI on the laptop. Asked for the phases to be adjusted to the new goals. |
| 2026-12-31 | Claude | Reordered the phases to follow the buying plan (DEC-018) and moved items to match. Added HW-020, SW-007 and SW-008. |
| 2026-12-31 | 1nvdrZim | Asked for a printable flowchart of the whole plan. |
| 2026-12-31 | Claude | Made a six-page printable map of the plan: all phases on one page, steps and checks for each, and the buying schedule. Kept out of the repo because it shows prices. |
| 2026-12-31 | 1nvdrZim | Approved the phase order and all the other recommendations. |
| 2026-12-31 | Claude | Recorded DEC-004, 005, 006, 008, 010, 018 and 019 as decided. Phase 0 closes at 10 pm as planned. |
| 2026-12-31 | 1nvdrZim | Closed phase 0 early and asked for phase 1 in two-week sprints, with the AI almost ready by March 1. |
| 2026-12-31 | Claude | Wrote the four sprints and added SW-009 to SW-016 and FT-010. Moved FT-001 to phase 1. |
| 2026-12-31 | 1nvdrZim | Status: Testing to Done. The owner closed phase 0. |
| 2026-12-31 | Claude | Created the sprint tickets in Jira with sprint labels, due dates and blocking links. Added a sprint page to the printable map. |
