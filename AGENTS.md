# Using fjell-registry 0.1.0a1 with an agent

When more than one kind of record has a reader, make the choice explicit and test that it cannot silently drift.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `Registry`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Register a reader for one coordinate and return a mismatched Item from a test double. Verify the wrong owner is rejected and a missing result has its own outcome.

**Skip it when appropriate.** A single injected reader used in one code path needs no dynamic dispatch.

**First test.** Try to register the same coordinate twice or dispatch a missing coordinate. Require an explicit failure and verify that the original choice still works.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.

---

## Working in the source repository

The following project notes apply to the source checkout. Some commands and links refer to tests or tools omitted from installed packages. Check the cited revision before comparing results.

# Fjell registry for Python

Work in `src/fjell_registry/__init__.py` and its tests. Keep changes within this component. Dispatch by the complete type sequence and recheck the identity returned by the reader.

Read [the playbooks](docs/playbooks.md) and the public API in [README.md](README.md).
Use Python 3.11+. Keep direct Fjell dependencies pinned to reviewed commits. Do not
introduce a dependency on the integration package or reach into a sibling working tree.
Exercise failure paths with synthetic data in a disposable environment. Keep credentials
and real customer data out of code, fixtures, logs and test output.

Add a failing regression for the smallest relevant input, implement the fix and run
the commands below. Report revisions, enabled features, backend versions, skipped
checks and residual risks. Publishing and deployments are separate tasks.

```sh
ruff check src tests
ruff format --check src tests
mypy src
python -m pytest --cov=fjell_registry --cov-branch
python -m build
```
