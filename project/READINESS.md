# Readiness check

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

What must be true before phases are opened and money is spent. Prices stay out of this
public repo; they are in the private build list.

## Will it work?

| Question | What we know | Still to prove | How |
| --- | --- | --- | --- |
| Does the robot walk? | The author built one that does | Our build, with some cheaper parts | Test leg in phase 3, whole robot in phase 5 |
| Do the parts fit our printer? | Every part was sliced for a 256 mm bed | Fit of our servos and bearings | Test leg in phase 3 |
| Does the AI run on our PC? | A 16 GB card has enough memory on paper | PyTorch version for this card, speed, speech | Phase 1: [laptop trial](software/SW-005-ai-brain-install/LAPTOP-TRIAL.md) |
| Can Rocky stay on all day? | The current server can't run him | A small PC with a 12 GB card | Specs are in HW-019. Buy after the laptop trial |
| Can the owner limit him? | The code has manual and autonomous only | Levels, switches and page | Planned in FT-009, HW-018 |
| Can he sleep and find his hub? | Nothing exists yet | Marker detection while walking | Phases 6 and 10. Not needed for a working robot |

## Time

Printing, from slicing every part with a generic fast profile (0.2 mm layers, 3 walls, 20% infill), not on the real printer:

| Prints | Printer time |
| --- | --- |
| One test leg and the test pieces | about 8 hours |
| Six legs, with foot caps | about 42 hours |
| Base in three parts, and splice plates | about 13 hours |
| Shell, bezel, plug and clips | about 16 hours |
| **Whole robot, without test pieces or reprints** | **about 70 hours** |

It uses about 1.8 kg of PLA and 40 g of TPU. Bambu Studio will give the real numbers.

## Before phase 1

Phase 1 needs no purchases.

- [x] The buying order and monthly limit are agreed (DEC-016)
- [x] The owner says to start (DEC-017)

## Before the first order, in phase 2

- [ ] The AI answers on the owner's PC, with no robot
- [ ] The build list prices and stock are checked again
- [ ] Every open decision in [DECISIONS.md](DECISIONS.md) that affects a purchase is settled
- [ ] Each part in the order matches its item's "Must match" column
- [ ] The time estimate is accepted
- [ ] The owner says to order
