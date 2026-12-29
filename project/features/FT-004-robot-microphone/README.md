---
id: FT-004
title: Hear through the robot's microphone
phase: 8
status: Planned
branch: ft/FT-004-robot-microphone
needs: HW-012, FIX-003, SW-005
---

# FT-004: Hear through the robot's microphone

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Sends the onboard microphone's sound to the PC for speech recognition.

## Steps

- [ ] Add a Pi service that sends 16 kHz mono sound
- [ ] Add a `robot` choice to the brain's microphone setting, with the PC mic as fallback
- [ ] Send only while the brain is connected, and only to that PC
- [ ] Add a mute control
- [ ] Tune wake word and startle for servo noise

## Done when

- [ ] 9 of 10 calls to "Rocky" are heard from 2 m while standing
- [ ] 7 of 10 are heard while walking
- [ ] Mute stops the sound leaving the robot

## Notes

Rocky ignores the microphone while he talks, so echo is already avoided. It also means he can't be interrupted by voice.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | 1nvdrZim | Asked for a microphone on board the robot. |
| 2026-12-29 | Claude | Wrote the design from how the brain handles sound today. The targets are proposals. |
