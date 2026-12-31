# Plan

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

The robot is built and tested exactly as designed first. Safety fixes come
next, then the AI. **Current phase: 0, planning.**

Each phase ends with a gate. The next phase starts when every line of the gate
is true, with one exception: work that only needs a PC, such as FT-001, may
start early. Item details are in the [tracker](TRACKER.md).

| Phase | Goal | Items |
| --- | --- | --- |
| 0. Planning | Agree the plan, parts and workflow | OPS-002 |
| 1. Purchasing and printing | Every part in hand, printed and checked | OPS-001, HW-001, HW-010 |
| 2. Hardware and electronics | Body assembled, wired and safe to power | HW-002 to HW-008 |
| 3. Software and calibration | Original software installed, legs calibrated | SW-001 to SW-003, HW-009, FIX-007 |
| 4. Test as is | A recorded baseline of the unchanged robot | SW-004 |
| 5. Safety and reliability | Safe enough for the AI to drive | FIX-001 to FIX-006, HW-011, HW-015, HW-018, FT-007, FT-009 |
| 6. Original AI brain | Rocky talks, sees and moves, unchanged | HW-014, SW-005, HW-013, HW-019, FIX-009 |
| 7. Local detection and training | Rocky sees continuously and learns our objects | FT-001 to FT-003 |
| 8. Onboard microphone | Rocky hears from the robot itself, and his brain moves to the always-on PC | HW-012, FT-004, SW-006 |
| 9. Sight and sound together | Spoken requests about what he sees | FT-005 |
| 10. Going home to charge | Rocky walks to his hub and sleeps there | HW-016, HW-017, FT-008 |
| 11. Later upgrades | See the ideas below | FT-006 |

## Phase 0: planning

- Review this plan, the build list and the workflow.
- Record the open decisions in [DECISIONS.md](DECISIONS.md).
- Work through the [readiness check](READINESS.md).

**Gate:** the owner is sure about the budget, the time and that it will work, and says to start phase 1. Nobody else opens a phase.

## Buying in stages

Parts are bought within a monthly limit (DEC-016), so work from phases 1 to 3
and 6 overlaps. The numbered phases still say what must be finished before the
whole robot moves on.

| Stage | Buy | Then do |
| --- | --- | --- |
| 1 | Nothing | Laptop AI trial |
| 2 | Pi, eye, camera and power bank | Set up the Pi, connect the AI, take training photos. No moving parts |
| 3 | Four servos with their hardware, then electronics, then battery and charger | Print, wire and move one leg on the bench |
| 4 | The other servos, only after the test leg works | Assemble the whole robot |
| 5 | Distance sensor, battery sensor and mode switches | Phase 5 |

Stage 1 costs nothing and only needs a PC, so it can start now. Buying starts
when the owner says so (DEC-012). Phase 5 still comes before the AI drives.

## Phase 1: purchasing and printing

1. Order the test-leg batch: 4 servos, a pack of horns, bearings and screws.
2. Print one leg and the test pieces while the parts ship.
3. Fit the servos and bearings. Adjust and reprint if needed.
4. Order the electronics, then the battery. Order the other servos once the test leg moves.
5. Print the other legs, the base and the shell.
6. Check every delivery against its item's Parts table.

**Gate:** the test leg fits and moves freely, all required parts are checked in, and all printed parts are finished.

## Phase 2: hardware and electronics

1. Assemble the body and legs. **Leave the servo horns loose.**
2. Wire battery, fuse, switch and converters. Measure 6.0 V before connecting anything else.
3. Wire the servo controller, then the Pi, eye and camera.
4. Print mounts for the electronics.

**Gate:** voltages are measured and written down, polarity and grounds are checked, and nothing gets warm at rest.

## Phase 3: software and calibration

The horns can only be fixed once software holds each servo at its center, so
the build is finished in this phase.

1. Flash the ESP32, then set up the Pi.
2. Robot on its stand: test each servo, fix the horns, set directions, trims and limits.
3. Stand up on the stand, then on the floor.

**Gate:** the robot stands level with all six feet down, and its calibration is saved in git.

## Phase 4: test as is

1. Test every pose, gait, emote and stop on the stand, then on the floor.
2. Record voltage, temperature, run time and video.
3. Give every problem an ID.

Until FIX-001 is done, the power switch is the real emergency stop.

**Gate:** the robot stands, walks, turns and sits from the phone, and SW-004 holds the results.

## Phase 5: safety and reliability

1. Fix the emergency stop first (FIX-001 and FIX-002).
2. Protect the control link and handle a lost Pi (FIX-003 and FIX-005).
3. Add the distance sensor (HW-011).
4. Measure the battery, then add sleep and low-battery behavior (HW-015, FT-007).
5. Add the autonomy levels, control page and switches (FT-009, HW-018).
6. Repeat the phase 4 tests.

**Gate:** stop works during every move, strangers on the wifi can't control the robot, and it stops for a box when the AI walks it. On low battery it lies down safely with no AI or wifi. Every autonomy level and switch does what it says.

## Phase 6: original AI brain

1. Run the brain on the PC alone, with a webcam and a PC microphone.
2. Measure graphics memory and how usable the PC stays.
3. Connect the robot: conversation first, then movement.

**Gate:** Rocky answers to his name, finds an object when asked, and the PC limits are recorded.

## Phase 7: local detection and training

1. Add continuous detection with a ready-made model.
2. Show it on the camera page, then use it to turn, search and follow.
3. Train on our own photos only for things the standard model misses.

**Gate:** Rocky follows a person safely, and any trained model beats the standard one on photos it never saw.

## Phase 8: onboard microphone

1. Record servo noise on the robot, then choose the mounting spot.
2. Send the sound to the PC, protected and with a mute.
3. Tune the wake word for a walking robot.

**Gate:** Rocky answers with no microphone at the PC.

## Phase 9: sight and sound together

**Gate:** "Rocky, go to the chair" works in 8 of 10 tries with no collisions.

## Phase 10: going home to charge

1. Walk to a hub he can see, lie down and sleep. A person plugs him in.
2. Search the room, then come back from other rooms on the same floor.
3. Run everything from one battery.
4. Review battery safety, then decide on automatic charging.

**Gate:** with the brain PC off, Rocky reaches his hub in 9 of 10 tries in the same room and goes to sleep.

## Phase 11: later upgrades

Ideas become items when work on them is agreed. Most come from deadpohl's
[roadmap](../ROADMAP.md).

- Balance sensor and foot pressure sensors
- Cleaner cables or a custom circuit board
- Turn toward whoever is speaking, which needs the four-mic array
- Run the object detector on a second PC
