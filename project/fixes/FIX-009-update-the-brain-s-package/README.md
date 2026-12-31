---
id: FIX-009
title: Update the brain's package versions
phase: 1
status: Planned
branch: fix/FIX-009-update-the-brain-s-package
needs: SW-005
---

# FIX-009: Update the brain's package versions

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Two of the brain's pinned packages need newer versions.

## Steps

- [ ] Finish the laptop trial with the new versions
- [ ] Update `brain/requirements.txt` and brain guide 01
- [ ] Run the tests and the trial's checks again

## Done when

- [ ] A clean install from the guide works on an RTX 50 card and on the always-on PC's card

## Notes

PyTorch 2.6.0 doesn't support RTX 50 cards. Version 2.8.0 for CUDA 12.8 does, according to its Windows build settings. `av` 19.0.0 was withdrawn by its makers for a memory bug, and they recommend 19.0.2 or later. With both changed, every package resolves for Windows and Python 3.13. Not run on a PC.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item. |
