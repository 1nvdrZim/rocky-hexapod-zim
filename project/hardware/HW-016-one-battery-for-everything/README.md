---
id: HW-016
title: One battery for everything
phase: 10
status: Idea
branch: -
needs: HW-004, HW-015
---

# HW-016: One battery for everything

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Runs the Pi from the main battery instead of a separate power bank, so there is only one battery to charge. From the original roadmap.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| 5 V converter for the Pi | 1 | 3 A or more, accepts the main battery's voltage |

## Instructions

1. Measure how much power the Pi, eye and camera use.
2. Choose the converter and add its own fuse.
3. Test it on the bench while the servos work hard.

## Done when

- [ ] The Pi shows no low-voltage warning while the robot walks
- [ ] Run time on one charge is measured

## Notes

With the power bank, a charging hub would have to charge two batteries.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item. |
