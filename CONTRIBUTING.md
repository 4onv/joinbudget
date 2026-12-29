# Contributing

Start with a synthetic input and the report you expected. Check existing issues for related work. Discuss changes to matching rules or output fields before implementation. Keep the default report free of raw keys and preserve the zero-dependency runtime.

1. Fork and clone the repository. Use the virtual environment steps in the README.
2. Run `python -m pip install ruff==0.17.8 build`.
3. Add a failing regression test, make the smallest fix and run the commands below.
4. Explain why the result is correct, what you tested, any AI assistance and any compatibility effects. Submit only work you can license under MIT.

```sh
python -m unittest discover -v
ruff check .
ruff format --check .
python -m build
```

## Starter work

- Count distinct keys present on both sides. Include a case with two repeated keys, an empty component and a key unique to each side. Update the example and preserve current fields.
- Document a two-column order and region example with an executable test demonstrating how a more specific key changes totals.

## Maintainer checklist

Reproduce bugs with synthetic data. Review privacy and dependency effects on every change. Compare the numeric results with a small explicit join. Review dependency alerts and proposed version bumps before merging. For a release, update version and changelog, run the checks in a clean checkout, inspect archive contents, install the wheel in a fresh environment and repeat the README command outside the checkout. Tag only the verified commit. Publish a GitHub release with limitations. The release workflow tests the tagged commit and attaches the wheel, source archive and checksums. Download and verify them. No automatic publishing.
