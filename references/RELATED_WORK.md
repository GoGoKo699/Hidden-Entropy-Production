# Related work

The central question is which **physical reservoir entropy-production rates** can realize the same device statistics. The exact transport formula and the Gaussian influence description are inputs to the inference problem.

| Source | What it supplies | What the present problem adds |
|---|---|---|
| [Martínez and Paz, Phys. Rev. Lett. 110, 130406 (2013)](https://doi.org/10.1103/PhysRevLett.110.130406) | Exact open dynamics, heat currents and entropy production for linear harmonic networks, including multiple reservoirs and overlapping contacts. | Fix the total damping and noise seen from the device, then optimize physical entropy production over all compatible reservoir spectra. |
| [Dhar and Roy, J. Stat. Phys. 125, 801–820 (2006)](https://arxiv.org/abs/cond-mat/0606465) | Exact Langevin and Green-function calculation of harmonic heat transport and correlations. | Use the device correlations together with calibrated response to constrain the inverse problem. |
| [Tamascelli et al., Phys. Rev. Lett. 120, 030402 (2018)](https://doi.org/10.1103/PhysRevLett.120.030402) and [Smirne et al., Open Syst. Inf. Dyn. 29, 2250019 (2022)](https://arxiv.org/abs/2209.00293) | Equality of Gaussian coupling-operator kernels gives equality of reduced dynamics and multi-time observables. | Apply this equality to a family of independent thermal baths with different heat rates, then characterize the compatible range. |
| [Albarelli, Vacchini and Smirne, Quantum Sci. Technol. 10, 015041 (2025)](https://arxiv.org/abs/2407.17886) | Heat and interaction-energy formulas from correlations associated with each bath. | Treat the bath-resolved correlations as hidden variables and infer the range from the device. |
| [Freitas and Esposito, Nat. Commun. 13, 5084 (2022)](https://doi.org/10.1038/s41467-022-32700-7) | Classical nonequilibrium thermodynamic inference from coarse-grained dynamics and a macroscopic lower bound. | Find exact attainable endpoints and a coherence-dependent certificate in a quantum harmonic setting. |
| [Rubino et al., Coarse-grained quantum thermodynamics](https://arxiv.org/abs/2507.15918) | Dependence of thermodynamic quantities on the observational level. | Quantify ambiguity in microscopic bath heat while holding the entire device process fixed. |
| [Bhartiya, Kramer and Gelbwaser-Klimovsky, Probing non-equilibrium baths](https://arxiv.org/abs/2608.09461) | A frequency-resolved temperature witness using a tunable probe coupled to the bath. | Use the device coordinates without a probe coupled directly to a selected reservoir. |

The one-mode construction combines Gaussian equivalence with harmonic transport to demonstrate ambiguity. The new claims investigated here are the sharp conditional interval, the matrix positivity criterion, and a physical coherence gap between commuting and general bath assignments. The [learning bridge](../learning/WANG_TRANSPORT_BRIDGE.md) explains the inherited transport identities using a single review.
