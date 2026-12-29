---
id: FT-003
title: Train on our own objects
phase: 7
status: Planned
branch: ft/FT-003-custom-training
needs: FT-001
---

# FT-003: Train on our own objects

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Teaches the detector things the standard model doesn't know.

## Steps

- [ ] List objects the standard model misses
- [ ] Take photos through the robot's own camera, in different light
- [ ] Label them, keeping some aside for testing only
- [ ] Train, then compare with the standard model on the test photos
- [ ] Record the dataset version, settings and scores

## Done when

- [ ] The trained model beats the standard one on photos it never saw
- [ ] It still recognizes the everyday objects we need

## Notes

Photos of people, homes and pets stay out of this public repo. Train only when Rocky isn't using the same graphics card. The language model itself is not trained in this plan.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | 1nvdrZim | Asked for a phase that adds and trains local AI. |
| 2026-12-29 | Claude | Limited training to the object detector for now, and wrote the steps. |
