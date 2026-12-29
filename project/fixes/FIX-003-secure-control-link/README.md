---
id: FIX-003
title: Protect the control link
phase: 5
status: Planned
branch: fix/FIX-003-secure-control-link
needs: -
---

# FIX-003: Protect the control link

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Any device on the same wifi can send movement commands and watch the camera.

## Steps

- [ ] Choose a simple login or token
- [ ] Protect commands, camera and, later, the microphone
- [ ] Keep the phone page easy to use

## Done when

- [ ] A device without the token can't move the robot, watch or listen

## Notes

Found by reading the code. FT-004 depends on this.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Found during the repo review. |
