# CEL rule layer - endocrine model (public)

The dataset in `model-data.json` describes a state of the human
neuro-endocrine system. This directory holds the structural rules any
such dataset must satisfy, written as CEL (Common Expression Language)
expressions instead of prose.

Why: a sentence in a document cannot be evaluated. An expression can.
Each rule compiles against the declared environment
(`environment.md`), evaluates against the dataset in milliseconds, and
either holds or produces the failing case. Rules are data: they can be
versioned, diffed, and regression-tested like the model itself.

Conventions:

- One rule per file under `rules/`; the header comment states the
  rule's purpose.
- Every rule must be failable. `tests.json` is the regression
  manifest; a rule nothing can fail is not a rule.
- This public layer carries the structural rules only (range,
  ordering, referential integrity). Layered and patient-specific rule
  sets build on the same environment shape elsewhere.

Run the regression suite:

```
pip install cel-python   # provides the celpy module; the PyPI name
                         # "celpy" is an unrelated placeholder
python3 cel/evaluate.py
```

Exit code 0 means every asserted expectation held.
