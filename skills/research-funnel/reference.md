# Reference

## Commands

| Command | What it does |
|---|---|
| `funnel init [--budget N]` | Start a funnel in this folder. `N` is the size of a pack in tokens (characters / 4), 3000 by default. |
| `funnel freeze FILE` | Record a research file. If it changes later, no step can start until you accept the new version. |
| `funnel freeze FILE --again` | Accept the new version. Quotes that moved to other lines are followed. Lists new and changed lines, the cards on them, and cards whose quote is gone. |
| `funnel freeze NEW --instead-of OLD` | The research file was renamed. |
| `funnel steps add FILE` | Add steps from JSON. |
| `funnel steps set ID field=value ... [--why TEXT]` | Change a step. `state=cut` needs `--why`; `state=planned` brings it back. |
| `funnel steps list [--json]` | List steps. |
| `funnel brief [FILE]` | Print instructions for turning the research, or one file of it, into cards. |
| `funnel cards add FILE` | Add cards from JSON. Adds all of them or none. |
| `funnel cards set ID field=value ... [--why TEXT]` | Change a card. The old values stay in its history. A new verdict needs `--why`, and so does changing where a must-card goes. |
| `funnel cards list [--step ID] [--verdict V] [--json]` | List cards. |
| `funnel cards show ID` | One card with its history. |
| `funnel cards renumber` | After a git merge: give cards with the same id their own. |
| `funnel check` | Look for anything that stops the next step from starting: changed research, wrong quotes, cards without a step. |
| `funnel start STEP [--force]` | Start a step and print its pack. `--force` starts it with open problems and writes them down. |
| `funnel pack STEP [--full] [--budget N] [--json]` | Print the pack again. |
| `funnel close STEP FILE` | Finish a step with proof. |
| `funnel prove CARD STEP PROOF...` | Give a new proof for a closed step, for example after a file moved or a card changed. |
| `funnel gaps [--json]` | Cards that are not yet used or dropped, and used ones that need a new look. |
| `funnel status [--json]` | One-screen summary. |

`FILE` can be `-` for standard input. JSON input is a list, one object, or one object per line. In `field=value`, lists are
separated by commas: `areas=api,totals`.

From another folder: `funnel --project FOLDER status`, with the option before the command.

**Exit codes.** 0 is fine. 1 means refused, problems found by `check`, or in `gaps` a must-card that is open or a used card
that needs a new look. 2 means the command was typed wrong. Reasons go to standard error. A command that says `refused`
changed nothing. One that says `error` met a problem with the computer, such as a full disk, and may have been saved.

## Card

| Field | |
|---|---|
| `claim` | The finding, in words that make sense without the research. 20 to 600 characters. |
| `kind` | `rule`, `number`, `pitfall`, `choice`, `decision` or `target`. |
| `source` | `file:line` or `file:first-last` in a frozen file. For a finding made while building, any text. |
| `quote` | At most 25 words from those lines, exactly as written. Spacing, `**`, backticks and curly quote marks do not count. |
| `steps` | Steps that need it. Best for a card that is needed once. |
| `areas` | Topic words that steps have. Without `steps`, **every** open step that shares an area gets the card and must answer for it. |
| `verdict` | `use-now` (default), `use-later`, `dropped` or `superseded`. All except `use-now` need a `why`. |
| `why` | The reason for the verdict. |
| `wake` | For `use-later`: an area or a date. The card shows up in steps with that area, or in every step from that date on, until it is answered. |
| `must` | `true` if ignoring it would ship something broken. A step cannot close without an answer for it. |
| `check` | For must-cards: how anyone can see that it was used. |

## Step

| Field | |
|---|---|
| `id` | A short word like `S1`. |
| `title`, `goal`, `done_when` | Text. All three are needed. |
| `areas` | Lowercase topic words. |
| `parents` | Steps that must be closed or cut before this one can start. The pack shows what they left, and one line for each step before them. |

## Close

| Field | |
|---|---|
| `summary` | One line that the next steps will read. |
| `applied` | List of `{"id", "proof"}`. |
| `not_applied` | List of `{"id", "reason", "then"}`. `then` is `dropped`, an open step, an area of an open step, or a date. If another open step also needs the card, `then` must be a step. If another step already used the card, `dropped` only means that this step does not need it. |
| `new_findings` | List of cards. Add `proof` to one that you already dealt with in this step. |

A card that is not a must-card may go unanswered. It then counts as MISSED until you prove it, drop it or move it.
A card that is moved after it was used has to be used again in its new place.

## What counts as proof

One or more of these, with spaces between them and no other words. Paths start from the folder that holds `.funnel`:

- `src/api.py` is a file that exists and is not empty
- `src/api.py:20` or `src/api.py:20-31` is a file with those lines, not all blank
- `tests/test_api.py::test_limit` is a file that contains that name
- `3f9c2ab` is a commit in this git repository
- `https://...` is a web address. It is not opened, because the funnel never uses the network.

The research files and the `.funnel` folder do not count. This shows that the proof exists. It does not judge the work.

## Files

Everything is plain text in `.funnel`, made to be committed to git: `project.json`, `cards.jsonl`, `steps.jsonl` and
`closes.jsonl`. Two programs can use it at the same time on one computer, and a save cut off by a crash is finished or
undone by the next command.

**After a git merge,** run `funnel check`. If both sides added cards, two cards can have the same id, and every command says
which. `funnel cards renumber` gives the second one a new id, also in the steps that closed with it. If it cannot tell which
of the two a closed step meant, it changes nothing and asks you.
