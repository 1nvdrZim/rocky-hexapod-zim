# Project workflow

*Part of a build of Rocky. Original creator: deadpohl, original repo: <https://github.com/deadpohl/rocky-hexapod>*

Every piece of work has an ID, a folder and a log. If it isn't in a log, it
isn't done.

| Page | What it is for |
| --- | --- |
| [PLAN.md](PLAN.md) | Phases, order of work and gates |
| [SPRINTS.md](SPRINTS.md) | The current phase in two-week steps |
| [TRACKER.md](TRACKER.md) | Every item and its status (generated) |
| [LOG.md](LOG.md) | Everything done, by whom and when (generated) |
| [DECISIONS.md](DECISIONS.md) | What was decided and why |

## IDs

| Type | Used for | Folder | Own branch |
| --- | --- | --- | --- |
| `HW-001` | A piece of hardware: parts, instructions, tests, notes | `hardware/` | Only when it changes code or CAD |
| `FT-001` | A new feature | `features/` | Always |
| `FIX-001` | A fix to something that exists | `fixes/` | Always |
| `SW-001` | Installing or testing the existing software | `software/` | No |
| `OPS-001` | Planning, buying, organizing | `ops/` | No |
| `DEC-001` | A decision | `DECISIONS.md` | No |

IDs are never reused. Dropped work keeps its ID, with the status `Dropped`.

**Status:** `Idea` → `Planned` → `Active` → `Testing` → `Done`. Use `Blocked`
when it is waiting, and `Dropped` when it is abandoned; the log says why.

## From idea to done

1. **Create the item.** Fill in what it is for, the steps and a "Done when" you can test.
2. **Start it.** A feature or fix gets its own branch from `main`, such as `ft/FT-001-object-detection`.
3. **Work and log.** Add a log line for each thing done, including failed tries.
4. **Test.** Set `Testing`, run the "Done when" list and write down the results. Code also needs `python -m pytest -q tests`.
5. **Merge.** The owner reviews and approves the merge into `main`.
6. **Close.** Tick the boxes and set `Done` on the branch before it is merged.

`main` only holds work that passed its tests. Two items never share a branch.

## Commands

Run these from the repo folder. They need Python 3 and nothing else.

```bash
python project/track.py new HW "Foot pressure sensors" --phase 10 --who 1nvdrZim
python project/track.py start FT-001 --who Claude
python project/track.py log HW-001 "Test leg printed. Bearing fit is good." --who 1nvdrZim
python project/track.py status HW-001 Testing --who 1nvdrZim
python project/track.py check
```

No terminal? Edit the item's `README.md` on GitHub and add a line at the end of
its log. Or tell an AI agent what you did and ask it to log it. After a manual
edit, someone must run `python project/track.py build` to refresh the overview pages.

## Jira

The same work is on the owner's private Jira board, project RockyHexapod. Jira
is for status, comments and handing out work. Instructions, designs, decisions
and the full log stay in this repo.

- Each phase is an epic. Each item is one ticket, and its title starts with the item's ID.
- Sprint work has a label, such as `sprint-1`, and a due date.
- "Is blocked by" links match the item's `needs`.
- **To give Claude a ticket, add the label `claude`** and tell Claude to work on its Jira tickets. The label doesn't open a phase.
- A new ticket needs only a title and what you want. Claude creates the item here and puts its ID in the ticket's title.
- Whoever changes an item's status changes it in both places.
- Claude posts through the owner's account, so its comments start with "Claude:".

| Status here | Status in Jira |
| --- | --- |
| `Idea` | To Do, with the label `idea` |
| `Planned` | To Do |
| `Active` | In Progress |
| `Blocked` | Its current column, with the label `blocked` |
| `Testing` | In Review |
| `Done` | Done |
| `Dropped` | Done, with the label `dropped` |

## Logging rules

- **Who** is the person or agent that did the work: `1nvdrZim`, `Claude`, or another agent's name.
- Log purchases, deliveries, prints, wiring, measurements, settings, tests, decisions and code changes.
- Say what was tested and what was not. "Works in simulation" is not "works on the robot".
- Correct a mistake with a new line. Don't rewrite old ones.
- Start commit messages with the ID, such as `HW-004: record converter voltages`.

**This repo is public.** Keep out passwords, wifi names, home addresses, order
numbers, network addresses, and photos or voice recordings of people. Prices
and orders stay in the private build list.

## Updates from the original project

Bring in deadpohl's changes as an `OPS` item on its own branch, and test them
before merging. Any original file changed here keeps its credit and license.
