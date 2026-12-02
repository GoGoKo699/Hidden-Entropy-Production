# From thermal transport to hidden entropy production

In a harmonic junction, each incoming thermal excitation has a known energy and a frequency-dependent probability to reach another lead. Given the lead temperatures and couplings, the energy exchanged between leads follows from that transmission. A device experiment has a different input. It can drive and measure the junction coordinates, but the individual lead couplings are hidden. The question is which reservoir entropy rates are compatible with the experiment.

## Reading the source

The educational anchor is Jian-Sheng Wang, Jian Wang and J. T. Lü, *Quantum thermal transport in nanostructures*, European Physical Journal B **62**, 381–404 (2008). The selected sections below use the numbering in the open arXiv:0802.2761v1 copy. [Open text](https://arxiv.org/abs/0802.2761) · [Journal record](https://doi.org/10.1140/epjb/e2008-00195-8)

| Read | Bring to this project |
|---|---|
| §2.1, Eq. (5) | The positive-frequency integral weighs the phonon energy, transmission and difference in Bose occupations. |
| §2.2.6, Eqs. (57), (63)–(65) | The Caroli trace resolves a transmission by lead. The retarded self-energies add in the inverse central Green function. |
| §§3.2.1–3.2.3, Eqs. (89), (107), (115)–(116) | Equilibrium lead correlations are temperature-weighted, and the central covariance is obtained by propagating the summed lead noise. |
| §3.2.5 | The harmonic limit of the reservoir energy-current calculation recovers the forward two-terminal Landauer expression. |

The review derives the ingredients of the forward problem. Martínez and Paz treat the exact harmonic transport problem with multiple reservoirs. Smirne and coauthors establish multi-time equivalence for Gaussian reservoirs with the same interaction-operator correlations. The matrix optimization over reservoir realizations and the finite-resolution certificate belong to the present project's science. [Martínez–Paz](https://arxiv.org/abs/1207.4256) · [Smirne et al.](https://arxiv.org/abs/2209.00293) · [Model and bounds](../science/model-and-bounds.md)

## Translate the notation

The project sets $`\hbar=k_{\mathrm B}=1`$ and uses positive frequencies. Force susceptibility and retarded displacement Green function can differ by an overall sign when the displacement Green function is defined with $`-i[q(t),q(0)]`$ and the force perturbation is $`-f^{\mathsf T}q`$. Use the project's convention $`G=(D-iA)^{-1}`$, where $`D`$ includes the dispersive part, throughout the inverse calculation. The overall sign cancels wherever the propagation appears as $`G(\cdot)G^\dagger`$.

| Object | In the review | In the project |
|---|---|---|
| Thermal occupation | $`f_\alpha(\omega)`$ | $`n_i(\omega)=(e^{\beta_i\omega}-1)^{-1}`$ |
| A lead's damping matrix | $`\Gamma_\alpha=i(\Sigma_\alpha^r-\Sigma_\alpha^a)`$ | $`2J_i`$ in the positive-frequency convention |
| Retarded propagation | $`G^r`$ in the Caroli trace | $`G`$, paired with $`G^\dagger`$ |
| Additive bath data | Retarded and lesser self-energies | $`A=\sum_iJ_i`$ and $`B=\sum_i n_iJ_i`$ |
| Temperature-resolved transmission | $`\operatorname{Tr}(G^r\Gamma_LG^a\Gamma_R)`$ | $`\tau_{ij}=4\operatorname{Tr}(J_i GJ_jG^\dagger)`$ |

The two quantum noise orderings carry factors proportional to $`n_i+1`$ and $`n_i`$. Their symmetric combination supplies $`(2n_i+1)J_i`$. With independent baths the contributions add, giving the device's symmetrized position spectrum $`S=G(A+2B)G^\dagger`$. The calibrated response yields $`A=-\operatorname{Im}(G^{-1})`$ and the deconvolved noise gives $`B=(G^{-1}S(G^{-1})^\dagger-A)/2`$. Real reciprocal spectra and the project's fixed mass, stiffness and counterterm convention make the two kernels comparable across reservoir realizations.

## A one-mode example

At one frequency, choose a single coordinate with total damping $`A=a>0`$ and three allowed occupations $`n_1<n_2<n_3`$. One realization couples only reservoir 2 with $`J_2=a`$, so $`B=an_2`$ and the rate at that frequency is zero. A second realization sets

```math
J_1=a\frac{n_3-n_2}{n_3-n_1},
\qquad J_2=0,\qquad
J_3=a\frac{n_2-n_1}{n_3-n_1}.
```

Both positive fractions add to one and their occupation-weighted sum is $`n_2`$. The second realization therefore has the same $`A`$, $`B`$ and device spectrum. Its transmission $`\tau_{13}=4J_1J_3|G|^2`$ is positive. Reservoir 3 is hotter and supplies energy at rate density $`\omega\tau_{13}(n_3-n_1)`$. Reservoir 1 absorbs that energy and has the larger inverse temperature. Their total entropy rate density is $`\omega\tau_{13}(\beta_1-\beta_3)(n_3-n_1)>0`$. Apply the same weights at each positive frequency to preserve the full Gaussian kernels. This example leaves the individual rates ambiguous even under ideal system-side measurements. [Model and bounds](../science/model-and-bounds.md)

## Reverse the forward calculation

1. **Describe the admissible bath couplings.** On the support of $`A`$, the positive matrices $`W_i=A^{-1/2}J_iA^{-1/2}`$ sum to the identity and obey $`\sum_i n_i W_i=X`$, where $`X=A^{-1/2}BA^{-1/2}`$. The one-mode fractions become positive matrix weights.
2. **Rearrange entropy before optimizing.** The pairwise transport expression looks quadratic in the weights. With $`K=A^{1/2}GA^{1/2}`$, the sum over the second reservoir replaces $`\sum_j(n_j-n_i)W_j`$ by $`X-n_iI`$. At fixed device data, the objective is affine in the remaining weights. This yields the semidefinite program.
3. **Read the endpoints physically.** Convexity in the Bose occupation bounds the maximum by an explicit mixture of the hottest and coldest reservoirs. The minimum may require couplings that mix the eigendirections of $`X`$. In the two-mode example, an allowed off-diagonal change lowers entropy to first order, while the diagonal change needed for positivity costs second order.
4. **Check when a positive rate is unavoidable.** A commutator between $`X`$ and $`K`$ captures the failure of the propagator to preserve occupation sectors. An occupation between allowed bath values can also force entropy when the relevant response has full support. The exact proof separates these effects by writing the bath terms in a larger block space.
5. **Allow measurement error.** The finite-resolution calculation needs validated error bounds for response and noise and a way to control variation across measured frequency intervals. Relaxing the matrix moments yields an outer interval without inverting the damping matrix. Nonnegativity allows a lower certificate to omit poorly resolved bands, and a thermal tail bound controls their contribution to the upper endpoint.

See the [exact proof](../science/model-and-bounds.md), [two-mode construction](../science/two-mode-example.md), [finite-resolution certificate](../science/finite-resolution.md) and [verification instructions](../verification/README.md).
