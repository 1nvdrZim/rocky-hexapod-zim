---
id: SW-002
title: Set up the Raspberry Pi
phase: 3
status: Planned
branch: -
needs: HW-006, HW-007, HW-008
---

# SW-002: Set up the Raspberry Pi

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Install the original robot software on the Pi, unchanged.

## Steps

- [ ] Flash Raspberry Pi OS Lite 64-bit with user `pi`, wifi and SSH
- [ ] Clone **this fork**. The guides link to the original repo (FIX-007)
- [ ] Copy `settings.example.conf` to `settings.conf` and fill it in
- [ ] Run `./setup.sh`, then reboot
- [ ] Run `main_serial.py --mock` and open the web page

## Done when

- [ ] The eye, camera page and driving page all work
- [ ] `settings.conf` is not in git

## Notes

Follow [guide 04](../../../docs/guides/robot/04-raspberry-pi.md). Never put wifi names, passwords or addresses in this repo.

## Log

| Date | Who | What |
| --- | --- | --- |
| 2026-12-29 | Claude | Created the item from the repo guides and code. |
