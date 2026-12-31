---
id: FT-001
title: Local object detection
phase: 1
status: Planned
branch: ft/FT-001-object-detection
needs: SW-005
---

# FT-001: Local object detection

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Finds common objects in the camera picture continuously, on the PC, with nothing sent to the cloud.

## Steps

- [ ] Add a detector module that reads the existing camera feed
- [ ] Start with YOLOX-S from OpenCV Zoo: 80 everyday objects, Apache 2.0 license
- [ ] Test on saved images and a webcam, with no robot
- [ ] Show the boxes and names in a window on the laptop
- [ ] Test people first, then pets, then everyday things
- [ ] Compare speed on the processor and on the GPU
- [ ] Give each result a name, position, confidence and time
- [ ] Add an on/off switch, following `brain/features.py`

## Done when

- [ ] On the webcam he finds a person in 9 of 10 tries, and 8 of 10 everyday things from its list
- [ ] At least 5 updates a second
- [ ] Speech is not visibly slower. Walking is checked in phase 7 (SW-008)
- [ ] Results older than 2 seconds are never used to move

## Notes

Development can start early, because it only needs a PC and a webcam. Detection must never be the only thing that stops the robot; that is HW-011's job.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | 1nvdrZim | Asked for local AI detection using the robot's camera. |
| 2026-12-29 | Claude | Wrote the first design and chose a starting model. The targets are proposals, not measurements. |
| 2026-12-31 | Claude | Moved to phase 1, sprint 3. People are tested first. |
