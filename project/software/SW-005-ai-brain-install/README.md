---
id: SW-005
title: Install the original AI brain
phase: 1
status: Planned
branch: -
needs: HW-014
---

# SW-005: Install the original AI brain

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Run the original brain on the AI computer, without the robot. Connecting it is SW-007, and letting it drive is SW-008.

## Steps

- [ ] Follow the [laptop trial](LAPTOP-TRIAL.md): install, then run without the robot, using the PC's webcam and microphone
- [ ] Fill in the results table and decide whether 12 GB of graphics memory is enough

## Done when

- [ ] Rocky answers to his name
- [ ] He names objects held up to the webcam
- [ ] GPU memory and reply time are recorded here

## Notes

**Known problem:** the project pins PyTorch 2.6.0 for CUDA 12.4. RTX 50-series cards need a build for CUDA 12.8 or later, available from PyTorch 2.7. The trial uses 2.8.0. Changing the version may affect the voice engine, so test speech first. The permanent change is FIX-009.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Found the PyTorch mismatch by checking PyTorch's release table and build settings. Not tested on a PC. |
| 2026-12-29 | 1nvdrZim | Asked for steps to set up and train on the 16 GB laptop and pass the result to the next PC. |
| 2026-12-29 | Claude | Wrote the laptop trial. Package versions resolve for Windows on paper; not run on a PC. |
| 2026-12-29 | Claude | Tested the guide's text-handling PowerShell commands in PowerShell 7 on Linux, with a stand-in for Ollama. The installs themselves were not run. |
