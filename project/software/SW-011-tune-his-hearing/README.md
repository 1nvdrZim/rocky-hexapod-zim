---
id: SW-011
title: Tune his hearing
phase: 1
status: Planned
branch: -
needs: SW-005
---

# SW-011: Tune his hearing

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Make sure he hears his name and understands the words, in a normal room.

## Steps

- [ ] Choose a microphone: `.venv-tts\Scripts\python rocky_voice.py --list-devices`, then add `--mic NAME`
- [ ] Say "Rocky" 10 times from 2 m, then again with a TV or music on
- [ ] Read 20 ordinary sentences and count the ones he gets right
- [ ] If needed, try a larger speech model with `--whisper-model medium` and compare memory and delay

## Done when

- [ ] He answers to his name 9 times in 10 from 2 m in a quiet room
- [ ] He understands 18 of 20 sentences
- [ ] False wake-ups in an hour of normal talk or TV are counted here

## Notes

The default speech model is Whisper small. This covers hearing words. Knowing who is speaking is SW-012. Not run yet.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-31 | Claude | Created the item. |
