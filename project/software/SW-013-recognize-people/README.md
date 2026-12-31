---
id: SW-013
title: Recognize people
phase: 1
status: Planned
branch: -
needs: SW-005
---

# SW-013: Recognize people

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Teach him faces, so he greets people by name.

## Steps

- [ ] Take 5 to 10 photos of yourself in different light
- [ ] Enroll them: `.venv-tts\Scripts\python faces.py --fetch`, then `faces.py enroll NAME photo1.jpg photo2.jpg`
- [ ] Enroll other people only with their permission
- [ ] Test in daylight, lamp light, from the side and with glasses or a hat

## Done when

- [ ] He names you in 9 of 10 tries, facing the camera
- [ ] He never gives a stranger your name in 10 tries

## Notes

Finding that a person is there is FT-001. This is knowing which person. Photos and face prints never go in this public repo. Not run yet.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-31 | Claude | Created the item. |
