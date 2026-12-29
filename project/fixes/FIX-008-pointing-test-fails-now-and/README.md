---
id: FIX-008
title: Pointing test fails now and then
phase: 5
status: Planned
branch: fix/FIX-008-pointing-test-fails-now-and
needs: -
---

# FIX-008: Pointing test fails now and then

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

`test_pointing_at_a_named_thing` in `tests/test_rocky_brain.py` can fail when the computer is busy. The robot is not affected: it runs gestures from a single worker.

## Steps

- [ ] Make the test send the gesture once, or wait for the worker to finish

## Done when

- [ ] The test passes 100 times in a row with other test files running

## Notes

The test queues a gesture for the worker, then runs the same gesture directly. `pointing` is only set at the end of `_point()`, so if both overlap, two gestures are recorded instead of one.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item. |
| 2026-12-29 | Claude | Failed once with test files running in parallel, then passed 3 of 3 alone. Forcing the overlap records two gestures. The test comes from the original project. |
| 2026-12-29 | Claude | Failed again in a parallel run, same test and same cause. Until it is fixed, run `tests/test_rocky_brain.py` by itself. |
