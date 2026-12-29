---
id: HW-017
title: Charging hub
phase: 10
status: Idea
branch: -
needs: HW-015, HW-016
---

# HW-017: Charging hub

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

The place Rocky goes to sleep and charge. It starts as a marked spot where a person plugs him in. Automatic charging comes later.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| Printed marker | 1 | Matte, seen by the camera from across the room |
| Flat pad with guides | 1 | Lets him settle in the same place each time |
| Charging contacts and charger | later | Chosen only after the battery safety review |

## Instructions

1. Print a marker and choose a spot on a flat, hard floor with nothing flammable around it.
2. Build a pad that guides the body into place.
3. Use it with hand charging first.
4. Review battery safety before designing any contacts.

## Done when

- [ ] Rocky settles in the same place 9 times out of 10
- [ ] The battery safety review is written and approved before any automatic charging

## Notes

**Safety:** the planned LiPo must never charge unattended, and it needs a balance connection. Automatic charging therefore needs a different power design: a battery pack with built-in protection and balancing, and a charger made for it. That may change weight, size and the servo supply. Nothing has been chosen.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item. |
