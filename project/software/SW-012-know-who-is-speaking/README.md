---
id: SW-012
title: Know who is speaking
phase: 1
status: Planned
branch: -
needs: SW-011
---

# SW-012: Know who is speaking

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Teach him your voice, so he knows when someone else is talking.

## Steps

- [ ] Record about a minute of your normal speech
- [ ] Enroll it: `.venv-tts\Scripts\python voice_id.py --fetch`, then `voice_id.py enroll NAME my_voice.wav`
- [ ] Enroll other people only with their permission
- [ ] Test you, another person, and you from across the room

## Done when

- [ ] He knows your voice in 9 of 10 sentences longer than a second
- [ ] He never calls a stranger by your name in 10 tries

## Notes

Voice prints stay in `brain/memory/`, which git ignores. Very short words are too short to recognize. This is not a security lock. Not run yet.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-31 | Claude | Created the item. |
