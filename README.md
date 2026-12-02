# Hidden Entropy Production

**Can a device certify heat flow between reservoirs it cannot measure?** Two microscopic bath setups can give the same response, fluctuations, and statistics for every experiment on the device. One setup may be at equilibrium while the other supports a steady heat current.

For a reciprocal harmonic network coupled to independent thermal bosonic reservoirs, a calibrated force response and the symmetrized position noise determine the total damping and noise spectra. Given the allowed bath temperatures, these two spectra determine a **sharp interval of compatible steady entropy-production rates**. A semidefinite program gives the lower endpoint. An explicit decomposition using the hottest and coldest baths attains the upper endpoint.

| What the device reveals | Result |
|---|---|
| An exactly thermal response and noise pair | A single equilibrium reservoir and a pair with a positive heat current can realize the same data. |
| Noise and response that mix different effective occupations | A commutator gives a positive lower bound on entropy production. A test against the allowed Bose occupations gives the complete zero criterion on the transmitting subspace. |
| A two-mode device with three bath temperatures | A stable continuum example has less entropy production with noncommuting bath spectra than with any commuting decomposition of the same data. |
| Calibrated spectra on a finite frequency grid | With certified spectral variation, a cellwise semidefinite program encloses the rate. A direct lower bound remains valid when some damping eigenvalues vanish. |

The rate refers to heat entering the physical reservoirs in the stationary undriven experiment. The method assumes independent Gaussian baths at known candidate temperatures, reciprocal linear couplings, complete access to the device coordinates, and a passive stationary response. The finite-grid scheme takes calibration error and regularity bounds as inputs.

## Read the science

| Question | Source |
|---|---|
| Why do different reservoirs give identical device experiments? How are the interval endpoints attained? | [Model, bounds, and proofs](science/model-and-bounds.md) |
| Can noncommuting bath couplings lower the minimum in a physical continuum model? | [Two-mode example](science/two-mode-example.md) |
| How do finite calibration error and spectral resolution affect the certificate? | [Finite-resolution inference](science/finite-resolution.md) |
| Which ingredients come from Gaussian dynamics and harmonic transport? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

## Learn the result

Start with the [study route](learning/README.md) or the [30 milestones](learning/MILESTONES.md). The [LLM reading guide](llms.txt) maps questions to proofs and checks.

## Reproduce the checks

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

The [verification guide](verification/README.md) explains the finite checks and their scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
