# Fjell registry for Python

**Source preview · Python 3.11+ · Apache-2.0**

Route each Fjell key to a reader registered for its entire type path.

Register the leaf kind followed by the immediate parent and then the remaining
ancestors. A primary key uses a one-element coordinate. Registration refuses duplicate
coordinates. Every successful lookup must return an Item with the original key.
Use a separate registry for each authorization context or inject an already scoped reader.

## Try this checkout

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
```

Register a scoped reader with `registry.register(("entry", "statement", "account"), reader)`.
Call `registry.get(key)` for a full Item or None. The registry leaves persistence and policy to the reader.

## Component boundary

- Python distribution `fjell-registry` exposes `fjell_registry`. See the [implementation](src/fjell_registry/__init__.py) and [contract tests](tests).
- Related Fjell dependencies in this language — [types](https://github.com/fjellgrunn/python-types) · [core](https://github.com/fjellgrunn/python-core) · [validation](https://github.com/fjellgrunn/python-validation)
- The [component guide](https://getfjell.com/registry.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-registry)
