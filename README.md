# Population Stability Index Lab

Compare baseline and current numerical distributions using fixed, caller-supplied bins and PSI.

A small, offline Python demonstration for reproducible experimentation. Inputs and outputs are local JSON. No real data, model service, or deployment is included.

## Run

Requires Python 3.11 or later; no third-party packages.

```bash
python app.py example.json
python -m unittest -v
```

Edit `example.json` or pass a different JSON file. Output is written to standard output; malformed inputs fail with an error. `test_app.py` covers edge cases and examples.

## Scope and limitations

PSI is a descriptive shift indicator, not a significance test or proof of model degradation. Caller supplies fixed boundaries; additive smoothing changes small samples. Missing/nonfinite values are rejected. Do not choose universal action thresholds without domain validation.
