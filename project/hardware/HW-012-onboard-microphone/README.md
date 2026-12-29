---
id: HW-012
title: Onboard microphone
phase: 8
status: Planned
branch: -
needs: HW-006, SW-005
---

# HW-012: Onboard microphone

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Lets Rocky hear from the robot instead of from a microphone at the PC.

## Parts

| Part | Qty | Must match |
| --- | --- | --- |
| Small USB microphone | 1 | Plug and play on Linux |

## Instructions

1. Test it on the PC first.
2. Plug it into the Pi and record while the robot stands, walks and talks.
3. Pick a spot away from the servos and print a soft TPU holder.

## Done when

- [ ] Speech recorded from 2 m is clear while standing
- [ ] Walking noise has been recorded and compared

## Notes

A four-mic USB array (reSpeaker XVF3800) is the upgrade if servo noise is a problem. Avoid bare I2S mics: they need GPIO18, which the eye's backlight uses. Software is FT-004.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
