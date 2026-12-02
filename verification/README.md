# Reproduce the entropy checks

From the repository root, run the following commands with Python 3.10 or newer.

```sh
python -m pip install -r verification/requirements.txt
python verification/check.py
```

The checks compare the bath-pair and affine entropy formulas on seeded real reciprocal models, reconstruct the spectral moments from response and noise, and evaluate the extreme-temperature upper endpoint. They also check the normalized and rank-robust positivity witnesses, including a singular total damping matrix, a single-temperature model, and a system-indistinguishable conducting model. A two-temperature example checks that the [finite calibration bound](../science/finite-resolution.md) covers the exact rate density at a frequency with singular damping, and certifies its positivity after a small response and noise perturbation.

At $`\omega=1`$, a three-variable constrained optimization checks the analytical minimum in the [two-mode example](../science/two-mode-example.md). The continuum check verifies the response poles and damping transform, then performs quadrature for the commuting, extreme-temperature, and feasible noncommuting bath spectra. The continuum gap printed by the script is the improvement of one feasible construction over the commuting optimum.

Representative output

```text
Two-mode minimum at ω=1: 0.2226086831; commuting minimum: 0.2252583934
Continuum minimum gap is at least 2.5598721e-06.
Best commuting rate: 0.0462974344; maximum rate: 0.1153610203
All entropy-production checks passed.
```

The checks use double-precision arithmetic. The [matrix proof](../science/model-and-bounds.md) establishes the bounds and the [example proof](../science/two-mode-example.md) establishes existence of a strict gap for a smooth continuum.
