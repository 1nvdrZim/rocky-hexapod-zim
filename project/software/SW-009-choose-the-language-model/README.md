---
id: SW-009
title: Choose the language model
phase: 1
status: Planned
branch: -
needs: SW-005
---

# SW-009: Choose the language model

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Pick the model that thinks, talks and looks at pictures. Start with the original choice, Gemma 4 12B, and change it only if a test gives a reason.

## Steps

- [ ] Talk to the original model for a few days and note wrong or slow answers
- [ ] Run the written conversations: `.venv-tts\Scripts\python chat_check.py --fetch`, then `.venv-tts\Scripts\python chat_check.py chat_scenarios\decalees_en.json --mode en`
- [ ] If it falls short, run the same tests with one other model that can see images
- [ ] Record memory use, reply time and quality for each, then choose

## Done when

- [ ] The choice and its test results are recorded here
- [ ] The first sound of a reply comes in under 2 seconds

## Notes

The code's author also used `qwen3-vl:8b-instruct`, but measured Gemma as better at telling left from right (32 of 32, against 18 of 32). The most useful alternative is a smaller model, if the memory test shows a 12 GB card is too tight. Not run yet.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-31 | Claude | Created the item. |
