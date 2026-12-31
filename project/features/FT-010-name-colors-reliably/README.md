---
id: FT-010
title: Name colors reliably
phase: 1
status: Planned
branch: ft/FT-010-name-colors-reliably
needs: FT-001
---

# FT-010: Name colors reliably

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Gives the main color of each thing he detects, measured from the picture.

## Steps

- [ ] Test first: hold up 20 colored things and count what the language model gets right on its own
- [ ] If it gets fewer than 18, build a color module that reads the middle of each detected box
- [ ] Correct for warm and cool room light
- [ ] Add an on/off switch and tests with sample pictures

## Done when

- [ ] He names the main color of 18 of 20 things, in daylight and lamp light

## Notes

The language model already mentions colors, so this is only built if the test shows it is needed. Patterned and shiny things are harder. Not run yet.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-31 | Claude | Created the item. |
