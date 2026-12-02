# Thirty milestones

The **14 background milestones** connect the thermal statistics of an individual harmonic mode to the forward multi-reservoir transport problem. The **16 research milestones** develop the inverse calculation, from a one-mode ambiguity through exact matrix bounds and a stable two-mode example to the guarantees available from finite-resolution measurements. For the reference sections and notation, see the [Transport bridge](WANG_TRANSPORT_BRIDGE.md).

| Milestones | Connection established |
|---|---|
| [M01](#m01-system-coordinates-and-reservoir-forces)–[M08](#m08-steady-response-and-preparation) | Coordinate access, Gaussian reservoirs, causal response and steady noise |
| [M09](#m09-single-frequency-transmission)–[M14](#m14-from-forward-model-to-inverse-question) | Forward heat and entropy, observable aggregate spectra and the inverse task |
| [M15](#m15-an-equilibrium-device-signature-with-hidden-heat)–[M21](#m21-from-a-local-optimum-to-a-steady-interval) | Matching device data, the semidefinite program and the attained interval |
| [M22](#m22-propagation-between-occupation-sectors)–[M24](#m24-when-zero-entropy-is-attainable) | Positive entropy witnesses and the exact zero criterion |
| [M25](#m25-the-diagonal-decomposition-restriction)–[M27](#m27-a-continuous-passive-realization) | Commuting baseline, noncommuting improvement and passive realization |
| [M28](#m28-deconvolution-with-error)–[M30](#m30-the-full-inference-problem) | Finite-resolution certification and scope of the full inference |

## Background and preliminaries

### M01 System coordinates and reservoir forces

**Central question.** What can an experimenter drive and measure in a harmonic device?

**Understanding target.** Identify the junction coordinates, their conjugate momenta and the linear reservoir forces. Locate a calibrated force drive on the device in the Hamiltonian.

**Prerequisites.** None within this map.

**Conceptual connection.** Separating the accessible coordinates from reservoir coordinates specifies which information is experimentally visible.

**Sources.** §1.1 of [Wang–Wang–Lü](https://arxiv.org/abs/0802.2761) · [Model and bounds](../science/model-and-bounds.md).

### M02 Thermal occupations

**Central question.** How does a reservoir temperature enter the statistics of a mode?

**Understanding target.** Read $`n_i(\omega)=(e^{\beta_i\omega}-1)^{-1}`$ as the mean occupation at positive frequency. Explain why the hotter bath has the larger occupation at every positive frequency.

**Prerequisites.** [M01](#m01-system-coordinates-and-reservoir-forces).

**Conceptual connection.** The same occupation ranks the pairwise heat direction and later supplies the coefficients of the occupation moment.

**Sources.** §2.1 of [Wang–Wang–Lü](https://arxiv.org/abs/0802.2761) · [Transport bridge](WANG_TRANSPORT_BRIDGE.md).

### M03 Spectral matrices and positivity

**Central question.** Why is a reservoir described by a positive matrix at each frequency?

**Understanding target.** View $`J_i`$ as a Gram matrix of coupling amplitudes after integrating out modes at the same frequency. Explain what its diagonal, cross terms and null space tell us about the force.

**Prerequisites.** [M01](#m01-system-coordinates-and-reservoir-forces), [M02](#m02-thermal-occupations).

**Conceptual connection.** The positivity of the Gram matrix becomes a physical constraint in the eventual optimization.

**Sources.** §2.2.6 of [Wang–Wang–Lü](https://arxiv.org/abs/0802.2761) · [Model and bounds](../science/model-and-bounds.md).

### M04 Retarded force response

**Central question.** How does the device respond to a drive on one coordinate?

**Understanding target.** Interpret $`G`$ as the linear susceptibility taking a vector of applied force amplitudes to position amplitudes. Use causality to distinguish retarded response from advanced propagation.

**Prerequisites.** [M01](#m01-system-coordinates-and-reservoir-forces).

**Conceptual connection.** The same propagation matrix appears in both spectroscopy and the forward transmission formula.

**Sources.** §§2.2.6 and 3.2.2 of [Wang–Wang–Lü](https://arxiv.org/abs/0802.2761) · [Transport bridge](WANG_TRANSPORT_BRIDGE.md).

### M05 Dissipation and dispersion

**Central question.** Which part of the inverse response measures dissipative coupling?

**Understanding target.** Explain why the project writes $`G^{-1}=D-iA`$, and how the positive sum $`A`$ controls damping. Identify the real dispersive contribution of the same bath in $`D`$.

**Prerequisites.** [M03](#m03-spectral-matrices-and-positivity), [M04](#m04-retarded-force-response).

**Conceptual connection.** All reservoir spectra contribute to the self-energy, even when data identify only their sum.

**Sources.** §2.2.6 of [Wang–Wang–Lü](https://arxiv.org/abs/0802.2761) · [Model and bounds](../science/model-and-bounds.md).

### M06 Symmetrized quantum noise

**Central question.** What does a symmetrized position correlation measure?

**Understanding target.** Distinguish the two orderings of a thermal force correlation from their symmetric combination. Explain why the force noise carries the factor $`2n_i+1`$ and why the one survives at zero occupation.

**Prerequisites.** [M02](#m02-thermal-occupations), [M03](#m03-spectral-matrices-and-positivity), [M04](#m04-retarded-force-response).

**Conceptual connection.** Propagating the independent bath fluctuations through the response gives the second device spectrum.

**Sources.** §§3.2.1–3.2.3 of [Wang–Wang–Lü](https://arxiv.org/abs/0802.2761) · [Transport bridge](WANG_TRANSPORT_BRIDGE.md).

### M07 Gaussian kernels

**Central question.** When do two-point correlations determine the reservoir's effects over time?

**Understanding target.** Explain how centered Gaussian force correlation functions factor into pairings. Identify why the symmetric noise and the force commutator supply the ordered two-point data.

**Prerequisites.** [M03](#m03-spectral-matrices-and-positivity), [M06](#m06-symmetrized-quantum-noise).

**Conceptual connection.** Ordered bath contractions enter interaction histories on both branches, including histories with device interventions.

**Sources.** [Smirne et al.](https://arxiv.org/abs/2209.00293) · [Model and bounds](../science/model-and-bounds.md).

### M08 Steady response and preparation

**Central question.** Why must the device lose its free transient before using the stationary noise formula?

**Understanding target.** Separate the homogeneous solution from the response driven by bath forces. Explain how a stable dissipative device and the stated reservoir preparation yield the stationary contribution.

**Prerequisites.** [M04](#m04-retarded-force-response), [M05](#m05-dissipation-and-dispersion), [M06](#m06-symmetrized-quantum-noise).

**Conceptual connection.** Preparation fixes the scope of statements about the full process, while stability justifies the steady transport and spectroscopy formulas.

**Sources.** §3.2.3 of [Wang–Wang–Lü](https://arxiv.org/abs/0802.2761) · [Model and bounds](../science/model-and-bounds.md).

### M09 Single-frequency transmission

**Central question.** How do two lead spectra and the device response combine to determine transmission?

**Understanding target.** Read the Caroli trace as the squared size of a propagated coupling between channels of two reservoirs. Use this form to see why a physical transmission is nonnegative.

**Prerequisites.** [M03](#m03-spectral-matrices-and-positivity), [M04](#m04-retarded-force-response), [M05](#m05-dissipation-and-dispersion).

**Conceptual connection.** The separate lead matrices survive in this expression even when the retarded response depends only on their sum.

**Sources.** §2.2.6 of [Wang–Wang–Lü](https://arxiv.org/abs/0802.2761) · [Transport bridge](WANG_TRANSPORT_BRIDGE.md).

### M10 Reservoir heat and entropy

**Central question.** How does a hot-to-cold heat current produce a positive entropy contribution?

**Understanding target.** Combine the Bose occupation difference with reciprocal transmission to find the heat gained by the colder lead. Weight the energy gained and lost by the respective inverse temperatures.

**Prerequisites.** [M02](#m02-thermal-occupations), [M08](#m08-steady-response-and-preparation), [M09](#m09-single-frequency-transmission).

**Conceptual connection.** Reciprocity pairs directed contributions into a nonnegative entropy rate at each frequency.

**Sources.** §§2.1 and 3.2.5 of [Wang–Wang–Lü](https://arxiv.org/abs/0802.2761) · [Martínez–Paz](https://arxiv.org/abs/1207.4256) · [Model and bounds](../science/model-and-bounds.md).

### M11 Recovering aggregate bath spectra

**Central question.** Which two matrix functions can calibrated device measurements recover?

**Understanding target.** Use the inverse force response to recover $`A`$ and deconvolve the symmetrized spectrum to recover $`B=sum_i n_iJ_i`$.

**Prerequisites.** [M05](#m05-dissipation-and-dispersion), [M06](#m06-symmetrized-quantum-noise), [M08](#m08-steady-response-and-preparation).

**Conceptual connection.** These two observable functions are the input to an inverse thermodynamic calculation.

**Sources.** [Transport bridge](WANG_TRANSPORT_BRIDGE.md) · [Model and bounds](../science/model-and-bounds.md).

### M12 Equal data and equal processes

**Central question.** Why can a sequence of device controls fail to reveal the bath decomposition?

**Understanding target.** Connect equality of $`A`$ and $`B`$ at all frequencies to equality of the ordered Gaussian force correlations. State the assumptions on the preparation and on keeping the same system–bath coupling operators.

**Prerequisites.** [M07](#m07-gaussian-kernels), [M08](#m08-steady-response-and-preparation), [M11](#m11-recovering-aggregate-bath-spectra).

**Conceptual connection.** An indistinguishable pair can agree on every adaptive device experiment in the modeled access class.

**Sources.** [Smirne et al.](https://arxiv.org/abs/2209.00293) · [Model and bounds](../science/model-and-bounds.md).

### M13 Dissipative support

**Central question.** What happens on a direction that receives no total bath damping?

**Understanding target.** Use positivity of each $`J_i`$ and the identity $`A=sum_iJ_i`$ to show that every $`J_i`$ vanishes on the kernel of $`A`$. Carry the decomposition to the support where the inverse square root is defined.

**Prerequisites.** [M03](#m03-spectral-matrices-and-positivity), [M05](#m05-dissipation-and-dispersion), [M11](#m11-recovering-aggregate-bath-spectra).

**Conceptual connection.** The dimension relevant to the matrix constraints is the rank of the observable total spectrum at that frequency.

**Sources.** [Model and bounds](../science/model-and-bounds.md).

### M14 From forward model to inverse question

**Central question.** Which data are supplied and which quantities must now be bounded?

**Understanding target.** Put all assumptions together. The forward calculation uses reservoir-labeled spectra, whereas the inverse task starts with device response, noise and a known temperature list. The desired output is the range of compatible undriven steady reservoir entropy rates.

**Prerequisites.** [M08](#m08-steady-response-and-preparation), [M10](#m10-reservoir-heat-and-entropy), [M11](#m11-recovering-aggregate-bath-spectra), [M12](#m12-equal-data-and-equal-processes), [M13](#m13-dissipative-support).

**Conceptual connection.** This question joins transport, Gaussian identifiability and matrix feasibility without equating any one of them with the desired entropy rate.

**Sources.** [Transport bridge](WANG_TRANSPORT_BRIDGE.md) · [Model and bounds](../science/model-and-bounds.md).


## Research results

### M15 An equilibrium device signature with hidden heat

**Central question.** Can one measured response and noise pair support both equilibrium and heat flow?

**Understanding target.** At a single coordinate, reproduce the decomposition of an intermediate bath into two positive weights on extreme temperatures. Show that the summed kernels agree and that the hot-to-cold transmission is positive.

**Prerequisites.** [M10](#m10-reservoir-heat-and-entropy), [M11](#m11-recovering-aggregate-bath-spectra), [M12](#m12-equal-data-and-equal-processes), [M14](#m14-from-forward-model-to-inverse-question).

**Conceptual connection.** The frequency-dependent scalar mixture gives a concrete failure of point identification even before matrix degrees of freedom enter.

**Sources.** [Transport bridge](WANG_TRANSPORT_BRIDGE.md) · [Model and bounds](../science/model-and-bounds.md).

### M16 Normalized matrix moments

**Central question.** How does the scalar mixture become an admissible matrix decomposition?

**Understanding target.** Derive $`W_i=A^{-1/2}J_iA^{-1/2}`$ on the support of $`A`$. Recognize $`sum_i W_i=I`$ and $`sum_i n_iW_i=X`$ as the conserved total and noise moments.

**Prerequisites.** [M13](#m13-dissipative-support), [M15](#m15-an-equilibrium-device-signature-with-hidden-heat).

**Conceptual connection.** The same congruence normalizes every candidate reservoir while preserving positivity.

**Sources.** [Model and bounds](../science/model-and-bounds.md).

### M17 Feasibility and interpolation

**Central question.** When does a measured occupation matrix admit a reservoir realization?

**Understanding target.** Use the extreme occupations to bound every eigenvalue of $`X`$. Construct the extreme-temperature weights from $`X`$ to see sufficiency, and check that interpolating two feasible tuples preserves the moments.

**Prerequisites.** [M16](#m16-normalized-matrix-moments).

**Conceptual connection.** The dissipative support and the occupation range turn a hidden-bath question into a compact convex feasible set at each frequency.

**Sources.** [Model and bounds](../science/model-and-bounds.md).

### M18 An affine entropy objective

**Central question.** How can a formula that multiplies two reservoir matrices become linear in the unknown couplings?

**Understanding target.** Expand the reciprocal pair contribution into a sum over bath labels. At fixed data, use the two matrix moment constraints to sum one label and identify the affine functional of $`W_i`$.

**Prerequisites.** [M10](#m10-reservoir-heat-and-entropy), [M16](#m16-normalized-matrix-moments), [M17](#m17-feasibility-and-interpolation).

**Conceptual connection.** This rearrangement preserves the physical heat law and makes its inverse minimization tractable.

**Sources.** [Model and bounds](../science/model-and-bounds.md).

### M19 Dual lower certificates

**Central question.** How can a feasible numerical solution certify a lower bound for all reservoir decompositions?

**Understanding target.** Distinguish a primal feasible decomposition from a feasible dual witness. Explain why a linear combination of the two matrix moments that is bounded by each objective coefficient gives a universal lower bound.

**Prerequisites.** [M17](#m17-feasibility-and-interpolation), [M18](#m18-an-affine-entropy-objective).

**Conceptual connection.** A known physical decomposition bounds the minimum from above. A dual-feasible point bounds it from below.

**Sources.** [Model and bounds](../science/model-and-bounds.md) · [Verification](../verification/README.md).

### M20 Why extreme temperatures attain the maximum

**Central question.** Why are intermediate temperatures unnecessary for maximizing the compatible rate?

**Understanding target.** Treat inverse temperature as a function of Bose occupation at the same frequency. Apply the positive matrix chord inequality to reduce the objective to the two extreme occupations, and check equality for the explicit extreme weights.

**Prerequisites.** [M02](#m02-thermal-occupations), [M17](#m17-feasibility-and-interpolation), [M18](#m18-an-affine-entropy-objective).

**Conceptual connection.** A scalar convexity argument controls every matrix quadratic form even when the weights themselves do not commute.

**Sources.** [Model and bounds](../science/model-and-bounds.md).

### M21 From a local optimum to a steady interval

**Central question.** Can optimizing independently at each frequency attain an integrated entropy bound?

**Understanding target.** Connect measurable matrix selections to positive spectral realizations under the stated integrability assumptions. Explain how interpolation between attaining spectra gives every rate between the two endpoints.

**Prerequisites.** [M03](#m03-spectral-matrices-and-positivity), [M08](#m08-steady-response-and-preparation), [M17](#m17-feasibility-and-interpolation), [M18](#m18-an-affine-entropy-objective), [M19](#m19-dual-lower-certificates), [M20](#m20-why-extreme-temperatures-attain-the-maximum).

**Conceptual connection.** The continuum realization is what turns the envelope of frequencywise calculations into a sharp physical interval.

**Sources.** [Model and bounds](../science/model-and-bounds.md) · [Two-mode construction](../science/two-mode-example.md).

### M22 Propagation between occupation sectors

**Central question.** How can the data alone show that every compatible realization produces entropy?

**Understanding target.** Interpret a nonzero commutator of $`X`$ with $`K=A^{1/2}GA^{1/2}`$ as mixing of different occupation sectors. Relate that mixing to the block expression for the sum of weighted transmissions.

**Prerequisites.** [M09](#m09-single-frequency-transmission), [M10](#m10-reservoir-heat-and-entropy), [M16](#m16-normalized-matrix-moments), [M18](#m18-an-affine-entropy-objective).

**Conceptual connection.** The commutator involves observable data and gives a positive lower contribution without selecting an unknown bath decomposition.

**Sources.** [Model and bounds](../science/model-and-bounds.md).

### M23 Occupations between the allowed values

**Central question.** How can zero commutator still fail to guarantee a zero-rate realization?

**Understanding target.** Explain why an occupation strictly between distinct allowed values requires mixing. Use interpolation between the adjacent occupations to identify the minimum variance in a scalar direction.

**Prerequisites.** [M02](#m02-thermal-occupations), [M16](#m16-normalized-matrix-moments), [M22](#m22-propagation-between-occupation-sectors).

**Conceptual connection.** The occupation variance and propagation commutator capture different reasons the sum of pair contributions can be positive.

**Sources.** [Model and bounds](../science/model-and-bounds.md).

### M24 When zero entropy is attainable

**Central question.** What must be true for a compatible realization to carry no steady entropy?

**Understanding target.** On the full-response support, combine commutation with the requirement that the occupation eigenvalues coincide with allowed bath occupations. Recover an attaining decomposition from their spectral projectors, and identify where a null response may weaken the condition.

**Prerequisites.** [M17](#m17-feasibility-and-interpolation), [M21](#m21-from-a-local-optimum-to-a-steady-interval), [M22](#m22-propagation-between-occupation-sectors), [M23](#m23-occupations-between-the-allowed-values).

**Conceptual connection.** The two mechanisms for positive certification combine into a sharp zero criterion under its support hypotheses.

**Sources.** [Model and bounds](../science/model-and-bounds.md).

### M25 The diagonal decomposition restriction

**Central question.** What changes if all reservoir matrices are forced to commute?

**Understanding target.** Explain why, for a simple spectrum of $`X`$, pairwise commuting feasible reservoir weights are diagonal in its eigenbasis. Solve the resulting scalar moment problem in each direction of the two-mode example.

**Prerequisites.** [M16](#m16-normalized-matrix-moments), [M18](#m18-an-affine-entropy-objective), [M19](#m19-dual-lower-certificates).

**Conceptual connection.** The commuting optimum provides a well-defined baseline for testing whether the hidden off-diagonal freedom changes the inferred lower endpoint.

**Sources.** [Two-mode construction](../science/two-mode-example.md) · [Verification](../verification/README.md).

### M26 A feasible off-diagonal improvement

**Central question.** How can a small off-diagonal change preserve the observed moments and lower the rate?

**Understanding target.** Track the coupled changes in the three weights for the displayed perturbation. Check their determinants and separate the linear objective gain from the quadratic diagonal adjustment.

**Prerequisites.** [M18](#m18-an-affine-entropy-objective), [M25](#m25-the-diagonal-decomposition-restriction).

**Conceptual connection.** The improvement is due to matrix freedom in the reservoir couplings and survives comparison with every commuting feasible tuple at the example frequency.

**Sources.** [Two-mode construction](../science/two-mode-example.md) · [Verification](../verification/README.md).

### M27 A continuous passive realization

**Central question.** How does a pointwise matrix example become a stable harmonic device?

**Understanding target.** Follow how a common passive damping spectrum fixes the susceptibility while a smooth perturbation redistributes its spectral weight. Identify the use of positive stiffness, damping and frequency-local continuity.

**Prerequisites.** [M05](#m05-dissipation-and-dispersion), [M08](#m08-steady-response-and-preparation), [M21](#m21-from-a-local-optimum-to-a-steady-interval), [M26](#m26-a-feasible-off-diagonal-improvement).

**Conceptual connection.** The strict pointwise gain over the commuting optimum persists on a band, giving a strict integrated entropy gap without perturbing the verified device observables.

**Sources.** [Two-mode construction](../science/two-mode-example.md) · [Verification](../verification/README.md).

### M28 Deconvolution with error

**Central question.** Which measurement errors can compromise an estimate of the observable spectral data?

**Understanding target.** Follow errors in the measured response and symmetrized noise through the deconvolution. Identify the conditioning needed for a matrix inverse and where additional care is needed near a loss of rank.

**Prerequisites.** [M11](#m11-recovering-aggregate-bath-spectra), [M13](#m13-dissipative-support), [M16](#m16-normalized-matrix-moments).

**Conceptual connection.** A near-singular measured quantity can inflate an uncertainty set even when each raw measurement error is small.

**Sources.** [Finite-resolution certificate](../science/finite-resolution.md).

### M29 Certifying a rate over a measured band

**Central question.** How can a finite collection of spectral estimates give a guaranteed continuum lower bound?

**Understanding target.** Explain how validated spectral error and regularity bounds extend an outer interval across each measured frequency cell. Use the nonnegativity of the bath-pair contributions for the lower bound on omitted bands and the thermal envelope for the upper bound.

**Prerequisites.** [M10](#m10-reservoir-heat-and-entropy), [M21](#m21-from-a-local-optimum-to-a-steady-interval), [M22](#m22-propagation-between-occupation-sectors), [M28](#m28-deconvolution-with-error).

**Conceptual connection.** A positive certificate can survive finite spectral resolution without establishing a sharp interval from the finite data.

**Sources.** [Finite-resolution certificate](../science/finite-resolution.md) · [Verification](../verification/README.md).

### M30 The full inference problem

**Central question.** What does the device tell us about physical reservoir entropy production?

**Understanding target.** Connect spectroscopy, Gaussian equivalence, the exact entropy interval, the noncommuting gain and the finite-resolution certificate. Explain which statements concern exact spectra, which concern a physically realized example and which are robust guarantees from bounded data.

**Prerequisites.** [M14](#m14-from-forward-model-to-inverse-question), [M15](#m15-an-equilibrium-device-signature-with-hidden-heat), [M21](#m21-from-a-local-optimum-to-a-steady-interval), [M24](#m24-when-zero-entropy-is-attainable), [M27](#m27-a-continuous-passive-realization), [M29](#m29-certifying-a-rate-over-a-measured-band).

**Conceptual connection.** The same device-side experiment can leave the entropy rate ambiguous or force it to be positive. The range and its lower certificate make that distinction quantitative.

**Sources.** [Model and bounds](../science/model-and-bounds.md) · [Two-mode construction](../science/two-mode-example.md) · [Finite-resolution certificate](../science/finite-resolution.md) · [Verification](../verification/README.md).
