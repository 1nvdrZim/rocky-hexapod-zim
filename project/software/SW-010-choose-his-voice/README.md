---
id: SW-010
title: Choose his voice
phase: 1
status: Planned
branch: -
needs: SW-005
---

# SW-010: Choose his voice

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Pick how Rocky sounds.

## Steps

- [ ] Make a sample of all 58 built-in voices from the `brain` folder: `.venv-tts\Scripts\python voices.py --page --language en --text "Friend! You came back. Good good good. This machine has many buttons. We fix together."`
- [ ] Open `logs\voices\index.html` and shortlist three
- [ ] Hold a real conversation with each: `rocky_voice.py @rocky --speaker-wav "builtin:NAME"`
- [ ] Choose the voice and its speed (`--speed`)

## Done when

- [ ] The voice and speed are recorded here
- [ ] Someone else understands five sentences in a row without help

## Notes

The original voice is `builtin:Adde Michal`. A cloned voice is possible from a short clip, but the author found cloning less clear. Clone only your own voice or one you have permission to use. The voice model is for noncommercial use only. Not run yet.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-31 | Claude | Created the item. |
