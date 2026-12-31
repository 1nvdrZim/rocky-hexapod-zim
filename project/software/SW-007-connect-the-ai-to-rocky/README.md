---
id: SW-007
title: Connect the AI to Rocky's head
phase: 2
status: Planned
branch: -
needs: SW-005, SW-002
---

# SW-007: Connect the AI to Rocky's head

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Connect the laptop's AI to the Pi, so Rocky sees through his own camera and shows his eye. Nothing moves, because there are no servos yet.

## Steps

- [ ] Run `main_serial.py --mock` on the Pi, which sends nothing to servos. The normal service expects an ESP32
- [ ] Set `ROBOT_HOST` on the laptop and run the check
- [ ] Talk to Rocky while he looks through his camera
- [ ] Take training photos with his camera for FT-003, and keep them out of git

## Done when

- [ ] He names an object held in front of his camera
- [ ] His eye reacts when he is spoken to

## Notes

From the code only; not tried without an ESP32. The control link is not protected yet (FIX-003), so use a trusted home network.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-31 | Claude | Created the item. |
