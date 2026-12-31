---
id: SW-014
title: Teach him your things and facts
phase: 1
status: Planned
branch: -
needs: SW-009
---

# SW-014: Teach him your things and facts

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Teach him objects and facts he should keep between sessions.

## Steps

- [ ] Show him 10 of your things, one at a time, and name each
- [ ] Restart him, then ask him to find each one
- [ ] Tell him 10 facts, restart him, and ask about them
- [ ] Check left, right and pointing requests
- [ ] Copy `brain\memory\` to a safe place

## Done when

- [ ] He finds 8 of 10 things after a restart
- [ ] He remembers 9 of 10 facts
- [ ] A backup restores correctly

## Notes

The code keeps one photo per object. The prompt holds up to 40 facts, so save the important ones. Training a detector on your own photos is FT-003 and waits for the robot's camera. Not run yet.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-31 | Claude | Created the item. |
