---
id: SW-006
title: Move the brain to the always-on PC
phase: 8
status: Planned
branch: -
needs: SW-005, HW-019
---

# SW-006: Move the brain to the always-on PC

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Move a brain that already works on the laptop to the always-on PC, with everything it has learned.

## Steps

- [ ] Finish the [laptop trial](../SW-005-ai-brain-install/LAPTOP-TRIAL.md) and keep a list of the exact versions: `pip freeze`
- [ ] Do steps 1 to 4 of the trial on the new PC, with the same versions. Don't copy `.venv-tts`: it only works where it was made
- [ ] Stop Rocky on the laptop, then copy the files below
- [ ] Repeat the trial's checks and measurements
- [ ] Set Rocky to start when the PC starts. In the PC's BIOS, turn on "power on after power loss"
- [ ] Set Windows never to sleep, and choose when updates may restart it
- [ ] Remove the laptop's copy once the new one works for a week, or keep it as a dated backup

## Done when

- [ ] Rocky recognizes the owner and remembers a fact taught on the laptop
- [ ] He comes back by himself after a restart and after a power cut, in Manual
- [ ] He runs for 24 hours without a crash

## Notes

| What | Where | Move it? |
| --- | --- | --- |
| Memories, faces, voices, known objects, room pictures | `brain/memory/` | **Yes.** Personal: copy by USB drive or the home network, never through this repo |
| Address of the robot | `brain/settings.conf` | Yes |
| Behavior switches | `brain/features.txt` | Yes, through git |
| Object detector we train (FT-003) | One model file | Yes |
| Language, speech and voice models | Ollama and download folders | Download again. They are the same for everyone |
| `.venv-tts`, `voice_cache`, `logs` | `brain/` | No. They are made again |

**What the laptop can train:** the object detector, on our own photos (FT-003). The 16 GB card does the slow training, and the small PC only runs the finished file. Teaching faces, voices and memories isn't training and works on either PC. The language model isn't trained in this plan.

Run only one brain at a time. Two would both try to control the robot, and their memories would drift apart.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item. |
| 2026-12-29 | Claude | Listed what moves to the new PC and what is made again, from the code. |
