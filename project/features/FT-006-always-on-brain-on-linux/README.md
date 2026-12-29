---
id: FT-006
title: Always-on brain on Linux server
phase: 8
status: Idea
branch: ft/FT-006-always-on-brain-on-linux
needs: SW-005, FT-004
---

# FT-006: Always-on brain on Linux server

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Moves Rocky's brain from the Windows PC to a dedicated Linux server with a 12 GB NVIDIA card, so he is ready whenever the robot is on.

## Steps

- [ ] Run the server audit and review its verdict. At least 10,120 MiB of graphics memory must be free at the busiest moment
- [ ] Install the pinned versions and record what works
- [ ] Use the right model server file name on Linux (`brain/llm.py` and `brain/preflight.py` look for `llama-server.exe`)
- [ ] Read free memory on Linux in `brain/preflight.py`
- [ ] Make sure the model server stops if the brain crashes, or it keeps the graphics memory
- [ ] Run with no sound card: sound in from the robot (FT-004), sound out through the robot's speaker (HW-013)
- [ ] Add a Linux launcher and a service that starts at boot and restarts after a crash
- [ ] Start the robot program at boot too, without moving the robot
- [ ] Wait quietly when the robot is off, and reconnect when it returns

## Done when

- [ ] After a server restart, Rocky answers with nobody touching the server
- [ ] After the robot is switched off and on, he reconnects by himself
- [ ] He runs for 24 hours without running out of graphics memory
- [ ] A person still has to give him control before he can walk

## Notes

Checked on Linux without a GPU: PyTorch 2.6.0 with CUDA 12.4 and every other pinned package offer Linux builds for Python 3.13. The llama.cpp project has a Linux CUDA build, and Ollama is the fallback. Nothing has been run on the server yet.

Other services already use the server's card. Run [SERVER-AUDIT.md](SERVER-AUDIT.md) with an AI agent on the server first: it checks everything and writes a report. Keep that report out of this public repo.

About 2 GB of graphics memory would be left, so object detection should start on the processor.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item. |
| 2026-12-29 | Claude | Checked which Windows-only parts need changing and that Linux builds exist. No code changed. |
| 2026-12-29 | 1nvdrZim | Said other services use the server's card, and asked for a file an AI agent on the server can follow to check a server-only setup. |
| 2026-12-29 | Claude | Wrote SERVER-AUDIT.md. The script was tested in a Linux container with a simulated graphics card, not on the server. |
