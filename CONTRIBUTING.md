# Contributing

Thank you for looking. Small, clear changes are the best kind.

**Set up.** Clone the repository. There is nothing to install.

```
python3 -m unittest discover tests
python3 example/run.py
```

**Where things are**

- `skills/research-funnel/scripts/funnel.py` is the whole tool.
- `skills/research-funnel/SKILL.md` is what the agent reads. `reference.md` has every command and field.
- `tests/test_funnel.py` has the tests. `example/` is a worked example, and it is also a test: if you
  change what the tool prints, run `python3 example/run.py > example/output.txt` and look at the difference.

**What fits**

- Bugs. A test that fails without your fix makes the review quick.
- Clearer refusals. If a message left you wondering what to do next, that is a bug too.
- Worked examples from a real project, with nothing private in them.
- Instructions for other agents that you have tried yourself.

**What does not fit**

- Dependencies, network calls or a server. One file with the standard library is the point.
- Ways to close a step without proof.
- Large rewrites without an issue first. Open one and we can agree on the direction.

Written with an AI tool? That is fine. Read it, run the tests, and be ready to explain it.

By sending a change you agree to share it under the MIT licence.
