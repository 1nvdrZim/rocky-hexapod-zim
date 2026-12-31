# Plan

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

The order follows the buying plan (DEC-016, DEC-018): the AI on a laptop first,
then Rocky's head, one leg, and the whole robot. The robot is still tested as
designed before safety fixes and new features. **Current phase: 1, AI on the laptop.**

Each phase ends with a gate. The next phase starts when every line of the gate
is true and the owner says so. Parts may arrive ahead of their phase, but moving on waits for the
gate. Item details are in the [tracker](TRACKER.md).

| Phase | Goal | Buy | Items |
| --- | --- | --- | --- |
| 0. Planning | Agree the plan, parts and workflow | Nothing | OPS-002 |
| 1. AI on the laptop | Rocky talks and sees through a webcam | Nothing | SW-005, SW-009 to SW-016, HW-014, FIX-009, FT-001, FT-010 |
| 2. Rocky's head | His own eye and camera, connected to the AI | Pi, eye, camera, power bank | OPS-001, HW-006 to HW-008, SW-002, SW-007, FIX-007 |
| 3. One working leg | One leg moves on the bench | Four servos and hardware, electronics, battery | HW-003 to HW-005, HW-010, HW-020, SW-001 |
| 4. The whole robot | Assembled, calibrated and standing | The other servos | HW-001, HW-002, HW-009, SW-003 |
| 5. Test as is | A recorded baseline of the unchanged robot | Nothing | SW-004 |
| 6. Safety and control | Safe enough for the AI to drive | Sensors and switches | FIX-001 to FIX-006, FIX-008, HW-011, HW-015, HW-018, FT-007, FT-009 |
| 7. AI on the robot | The AI drives him, and he learns our objects | Speaker, if wanted | SW-008, FT-002, FT-003, HW-013 |
| 8. Onboard microphone | Rocky hears from the robot itself, and his brain moves to the always-on PC | Microphone, always-on PC | HW-012, FT-004, HW-019, SW-006 |
| 9. Sight and sound together | Spoken requests about what he sees | Nothing | FT-005 |
| 10. Going home to charge | Rocky walks to his hub and sleeps there | Hub parts | HW-016, HW-017, FT-008 |
| 11. Later upgrades | See the ideas below | | FT-006 |

## Phase 0: planning

- Review this plan, the build list and the workflow.
- Record the open decisions in [DECISIONS.md](DECISIONS.md).
- Work through the [readiness check](READINESS.md).

**Gate:** the owner is sure about the budget, the time and the plan, and closes the phase. Nobody else opens a phase.

**Closed by the owner on 2026-12-31.**

## Phase 1: AI on the laptop

Four two-week sprints, from January 4 to February 28, 2027. Details are in [SPRINTS.md](SPRINTS.md).

1. Get him talking: install, measure and choose the language model.
2. Voice and hearing: choose his voice, tune his hearing, and teach him who is speaking.
3. What he sees: faces, people, pets, things and colors.
4. Make him yours: teach him things and facts, set his personality, then rehearse and save it all.

**Gate:** the rehearsal (SW-016) passes, the trial's results table is filled in, and we know whether a 12 GB card is enough.

## Phase 2: Rocky's head

1. Order the Pi, eye, camera, power bank and cables.
2. Set up the Pi with the eye and camera. No servos and no ESP32 yet.
3. Connect the laptop's AI to the Pi's camera and eye (SW-007).
4. Take training photos with his own camera.

**Gate:** he names objects through his own camera, his eye reacts, and nothing needed the servos.

## Phase 3: one working leg

1. Order four servos with horns, bearings and screws. Measure a servo, then print one leg.
2. Order the electronics. Solder the servo boards and flash the ESP32.
3. Order the battery, charger and safe bag. Wire battery, fuse, switch and converters. Measure 6.0 V before connecting anything else.
4. Test the leg on the bench (HW-020).

**Gate:** voltages are written down, nothing gets warm at rest, and the leg moves freely through its range. Only then are more servos bought.

## Phase 4: the whole robot

1. Order the other servos as the budget allows, always the same listing.
2. Print the other legs, the base and the shell.
3. Assemble the body and legs with the servo horns loose, then wire everything.
4. Robot on its stand: test each servo, fix the horns, set directions, trims and limits.
5. Stand up on the stand, then on the floor.

**Gate:** every required part is checked in, the robot stands level with all six feet down, and its calibration is saved in git.

## Phase 5: test as is

1. Test every pose, gait, emote and stop on the stand, then on the floor.
2. Record voltage, temperature, run time and video.
3. Give every problem an ID.

Until FIX-001 is done, the power switch is the real emergency stop. The AI stays disconnected.

**Gate:** the robot stands, walks, turns and sits from the phone, and SW-004 holds the results.

## Phase 6: safety and control

Fixes that only need code can be written and tested in simulation earlier.

1. Fix the emergency stop first (FIX-001 and FIX-002).
2. Protect the control link and handle a lost Pi (FIX-003 and FIX-005).
3. Add the distance sensor (HW-011).
4. Measure the battery, then add sleep and low-battery behavior (HW-015, FT-007).
5. Add the autonomy levels, control page and switches (FT-009, HW-018).
6. Repeat the phase 5 tests.

**Gate:** stop works during every move, strangers on the wifi can't control the robot, and it stops for a box in its path. On low battery it lies down safely with no AI or wifi. Every autonomy level and switch does what it says.

## Phase 7: AI on the robot

1. Let the original AI drive him, on the stand and then on the floor (SW-008).
2. Test the detection from phase 1 again through his own camera, while he walks.
3. Show it on the camera page, then use it to turn, search and follow.
4. Train on our own photos only for things the standard model misses.

**Gate:** he walks to an object when asked and stops for a box while the AI walks him. He follows a person safely, and any trained model beats the standard one on photos it never saw.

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
