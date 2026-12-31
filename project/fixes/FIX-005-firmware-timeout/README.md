---
id: FIX-005
title: Relax or hold safely if the Pi stops
phase: 6
status: Planned
branch: fix/FIX-005-firmware-timeout
needs: -
---

# FIX-005: Relax or hold safely if the Pi stops

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

If the Pi crashes, the servos hold their last position with full force and nothing takes over.

## Steps

- [ ] Decide what is safest: hold, sit or relax
- [ ] Add a timeout in the ESP32 firmware
- [ ] Test by unplugging USB on the stand

## Done when

- [ ] Unplugging the Pi gives the chosen safe result within 1 s

## Notes

Found by reading the code.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Found during the repo review. |
