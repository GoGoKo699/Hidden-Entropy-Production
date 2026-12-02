# Model and sharp entropy bounds

A reciprocal harmonic device couples to independent bosonic baths at known candidate temperatures. An experimenter can apply forces to the device and measure its fluctuations. The individual bath spectra remain unknown. The inference target is the entropy production in the undriven steady state, defined using the energy flux of each physical bath. We set $`\hbar=k_{\mathrm B}=1`$. All spectral quantities below refer to $`\omega>0`$ unless stated otherwise.

## Device and reservoirs

Take real device coordinates and momenta $`q,p\in\mathbb R^d`$, a positive definite mass matrix $`M`$, and a positive definite stiffness $`V`$. A continuum representation of the harmonic Hamiltonian is

```math
H =
\frac12 p^{\mathsf T}M^{-1}p+\frac12 q^{\mathsf T}Vq
+\frac12\sum_i\int_0^\infty
\left[
\pi_i(\nu)^{\mathsf T}\pi_i(\nu)
+\nu^2\left\|y_i(\nu)-\frac{C_i(\nu)^{\mathsf T}q}{\nu^2}\right\|^2
\right]d\nu .
```

The square includes the counterterm, so $`V`$ is the static renormalized stiffness. Each force coupling $`C_i`$ is real. The bath spectral matrices and occupation numbers are

```math
J_i(\omega)=\frac{\pi}{2\omega}C_i(\omega)C_i(\omega)^{\mathsf T},
\qquad
n_i(\omega)=\frac{1}{e^{\beta_i\omega}-1}.
```

We consider a finite list of distinct, finite, positive inverse temperatures, ordered so $`n_1<\cdots<n_k`$. Equal temperatures may be merged by adding their spectral matrices. Zero coupling to any candidate is allowed. The free bath states at preparation are thermal and independent of each other and the device. We assume well-defined passive continuum couplings and a decaying retarded response, so the steady solution loses the device preparation and initial transients. A sufficient spectral integrability condition for the expressions below is finiteness of $`\int_0^\infty (\omega^{-1}+1+2n_k)\operatorname{tr}A\,d\omega`$, with the stationary response assumption imposed separately.

Define the two aggregate matrices

```math
A=\sum_i J_i,\qquad B=\sum_i n_i J_i.
```

Use the Fourier convention $`f(\omega)=\int e^{i\omega t}f(t)\,dt`$. A weak calibrated force acting through $`-q^{\mathsf T}f(t)`$ has retarded position response $`G`$. Eliminating the bath coordinates gives, for $`\operatorname{Im}z>0`$,

```math
G(z)^{-1}=V-z^2 M-\frac{2z^2}{\pi}
\int_0^\infty \frac{A(\nu)}{\nu(\nu^2-z^2)}\,d\nu.
```

Its boundary value is $`G=(D-iA)^{-1}`$, where $`D`$ is real symmetric and includes the principal value of the integral. We assume finite invertible boundary values of $`G`$ almost everywhere on the dissipative continuum. For a complex matrix use $`\operatorname{Im}H=(H-H^\dagger)/(2i)`$ and write $`\operatorname{Re}_{\mathrm{entry}}H`$ for the ordinary entrywise real part. Reciprocity gives $`G^{\mathsf T}=G`$, and subtraction of the inverse resolvents gives

```math
\operatorname{Im}G=G A G^\dagger=G^\dagger A G .
```

### What system experiments determine

Write $`F_i^0(t)`$ for the free force of bath $`i`$. Its symmetrized two-sided spectral matrix at positive frequency is $`J_i(1+2n_i)`$. For example, a free oscillator at frequency $`\nu`$ contributes the symmetrized position correlation $`(1+2n_i(\nu))\cos(\nu t)/(2\nu)`$. Fourier transformation gives the stated normalization. The vacuum commutator is independent of temperature, with time-domain expression $`-(2i/\pi)\int_0^\infty J_i(\nu)\sin(\nu t)d\nu`$.

The joint bath is centered and Gaussian. All ordered contractions of its total force on the device are therefore determined by its commutator and symmetrized correlation, which use $`A`$ and $`A+2B`$. Expanding the forward and backward evolutions with any intervening system operations gives Gaussian contour contractions of the same force. Equal $`(A,B)`$ thus gives the same process for all well-defined system-only instruments and reference-assisted or adaptive protocols with the same device Hamiltonian and fixed system–bath interaction during the protocol. The counterterm is fixed by $`A`$. This uses the Gaussian correlation equivalence underlying the multi-time result of Smirne et al. [Source](https://arxiv.org/abs/2209.00293)

The two aggregate matrices can also be recovered from system experiments. In the stationary state the position fluctuation spectrum $`S`$, in the same two-sided symmetrized convention, satisfies

```math
S=G(A+2B)G^\dagger,
\qquad
A=-\operatorname{Im}(G^{-1}),
\qquad
B=\frac12\left[G^{-1}S(G^{-1})^\dagger-A\right].
```

Full coordinate force response and calibrated two-time symmetrized position correlations suffice. The equalities use exact spectra, with the system calibration and data errors addressed separately in the finite-resolution result.

## Heat and entropy of a given realization

The transmission coefficient and outgoing heat current of bath $`i`$ are

```math
\tau_{ij}=4\operatorname{tr}(J_i G J_j G^\dagger),\qquad
I_i=\int_0^\infty \omega\sum_j\tau_{ij}(n_i-n_j)\frac{d\omega}{2\pi}.
```

These formulas use the energy change of the bare free bath. To see the normalization, let $`H_i(z)=(2/\pi)\int_0^\infty \nu J_i(\nu)/(\nu^2-z^2)\,d\nu`$ be the response feeding the device position back into the force from bath $`i`$. Its imaginary part is $`J_i`$. In the steady state the energy lost by bath $`i`$ equals the power of $`F_i^0+H_i*q`$ on $`\dot q`$. The difference is the time derivative of their interaction energy, whose stationary expectation is constant. The local counterterm likewise contributes a total time derivative. Symmetrized cross spectra give the free-force power density $`2\omega(1+2n_i)\operatorname{tr}(J_i\operatorname{Im}G)`$ and the feedback contribution $`-2\omega\operatorname{tr}(J_i S)`$. Using the response identity and the formula for $`S`$ gives $`I_i`$ above. These are the multi-terminal harmonic transport equations in the present conventions. See [Martínez and Paz](https://arxiv.org/abs/1207.4256) and [Dhar and Roy](https://arxiv.org/abs/cond-mat/0606465).

The coefficient $`\tau_{ij}=4\|J_i^{1/2}G J_j^{1/2}\|_{\mathrm F}^2`$ is nonnegative and symmetric by reciprocity and invariance of the Frobenius norm under transpose. The currents sum to zero. The entropy production rate is

```math
\dot\Sigma=-\sum_i\beta_i I_i
=\int_0^\infty s(\omega)\frac{d\omega}{2\pi},
\qquad
s(\omega)=\omega\sum_{i<j}(\beta_i-\beta_j)(n_j-n_i)\tau_{ij}\ \,\geq 0.
```

There is no applied work in this steady-state formula. The calibration force is used in separate response measurements.

## The compatible interval

Consider one frequency and let $`\mathcal R=\operatorname{ran}A`$. Since $`0\preceq J_i\preceq A`$, every candidate $`J_i`$ is supported on $`\mathcal R`$. Inverses of $`A^{1/2}`$ in the next display act on $`\mathcal R`$, and all normalized matrices are compressed to $`\mathcal R`$.

```math
W_i=A^{-1/2}J_i A^{-1/2},\qquad
X=A^{-1/2}BA^{-1/2},\qquad K=A^{1/2}G A^{1/2}.
```

At $`A=0`$ the compatible density is zero. Otherwise, the complete set of decompositions is

```math
\mathcal F(X)=
\left\{(W_i)_i : W_i\succeq0,\quad \sum_i W_i=I_{\mathcal R},
\quad \sum_i n_i W_i=X,\quad W_i\text{ real symmetric}\right\}.
```

A datum is compatible precisely when $`B`$ is supported on $`\mathcal R`$, is real symmetric and satisfies $`n_1 I_{\mathcal R}\preceq X\preceq n_k I_{\mathcal R}`$. Necessity follows by summing the constraints. For $`k\geq 2`$, sufficiency follows from the explicit extremal-temperature construction below. For $`k=1`$ the condition requires $`B=n_1 A`$ and the interval is zero.

Although the transmissions depend on pairs of bath spectra, $`s`$ is affine on the set of decompositions with fixed aggregate matrices:

```math
s=4\omega\sum_i \operatorname{tr}(W_i F_i),
\qquad
F_i=\beta_i\operatorname{Re}_{\mathrm{entry}}
  \bigl[K(X-n_i I_{\mathcal R})K^\dagger\bigr].
```

Indeed, $`\tau_{ij}=4\operatorname{tr}(W_i K W_j K^\dagger)`$, and summing the ordered pairs with coefficients $`\beta_i(n_j-n_i)`$ recovers the entropy expression. Minimization over $`\mathcal F(X)`$ is a finite semidefinite program. Equivalently, the minimum solves

```math
\begin{aligned}
\operatorname{minimize}_{J_i\succeq 0}\quad&
  4\omega\sum_i\beta_i\operatorname{tr}\bigl[
    J_i\operatorname{Re}_{\mathrm{entry}}
       (G(B-n_iA)G^\dagger)\bigr],\\
\text{subject to}\quad&
  \sum_iJ_i=A,\qquad\sum_in_i J_i=B ,
\end{aligned}
```

over real symmetric matrices. This form uses no inverse of $`A`$. The dual in the normalized variables is

```math
s_{\min}=4\omega\sup_{U,V_0}
  \left\{\operatorname{tr}(U+V_0 X):
    U+n_i V_0\preceq F_i\ \text{in every bath}\ i\right\},
```

with real symmetric $`U,V_0`$. Weak duality follows by tracing the inequalities against the positive matrices $`W_i`$. Strict dual feasibility holds by taking $`V_0=0`$ and $`U`$ sufficiently negative. The primal feasible set is compact. Standard semidefinite duality therefore gives equality of the primal value with the dual supremum, including when the aggregate lies on a feasibility boundary.

### The upper endpoint uses the extreme temperatures

Put $`\beta(n)=\omega^{-1}\log(1+1/n)`$. For fixed $`X`$ the function $`n\mapsto \beta(n)(X-n I_{\mathcal R})`$ is convex in the positive-semidefinite order, since its second derivative is

```math
\frac{(2n+1)X+n I_{\mathcal R}}{\omega n^2(n+1)^2}\succeq 0 .
```

The chord between $`n_1`$ and $`n_k`$ bounds this function above for each candidate $`n_i`$. Congruence by $`K`$ and taking the real part preserve the order on real symmetric matrices. When the chord is traced against the $`W_i`$, its two endpoint coefficients sum to

```math
W_k^*=\frac{X-n_1 I_{\mathcal R}}{n_k-n_1},
\qquad W_1^*=I_{\mathcal R}-W_k^*.
```

Hence $`(W_1^*,W_k^*)`$, with all intermediate weights zero, attains the upper bound. For a single device coordinate the lower endpoint also has a closed form. One uses the two adjacent occupations bracketing the scalar $`X`$, with convex-combination weights, because the piecewise linear interpolation of the sampled convex function is its lower convex envelope on the finite list.

### Attainment over frequencies

The sharp steady-state interval is

```math
\left[\int_0^\infty s_{\min}(\omega)\frac{d\omega}{2\pi},
\quad
\int_0^\infty s_{\max}(\omega)\frac{d\omega}{2\pi}\right].
```

For Borel measurable spectra, the feasible sets in the original $`J_i`$ variables have Borel graphs and compact sections. Their continuous affine objectives admit measurable optimizing selections by the measurable maximum and selection theorems. This argument permits rank changes because the original variables have fixed dimension. All selections satisfy $`0\preceq J_i\preceq A`$, so the bath couplings $`C_i=(2\omega/\pi)^{1/2} J_i^{1/2}`$ have the required integrability under the same aggregate bound. Each selection keeps the retarded response and its stability fixed. Convex interpolation of the endpoint spectra gives every integrated rate between the extrema. The construction allows arbitrary measurable couplings with the stated integrability. A prescribed microscopic frequency dependence would impose additional constraints.

Finiteness follows from $`\operatorname{Im}K=KK^\dagger=K^\dagger K`$. In particular $`K`$ is normal with $`\|K\|\leq1`$, so each transmission is bounded by four times the device dimension. At fixed positive bath temperatures $`\omega n_k(\omega)`$ is integrable from zero to infinity.

## Certifying positive entropy production

The lower endpoint certifies positive reservoir entropy production if it is strictly positive. A direct witness can be evaluated without solving the program. For $`k\geq 2`$ define

```math
m_\beta=\min_{i<j}\frac{\beta_i-\beta_j}{n_j-n_i}>0,
\qquad
v(\lambda)=(\lambda-n_\ell)(n_{\ell+1}-\lambda)
\quad\text{for }n_\ell\leq\lambda\leq n_{\ell+1}.
```

With zero at the candidate occupations, $`v`$ is well-defined throughout the feasible interval. For each compatible decomposition,

```math
s\ \geq\ 2\omega m_\beta\!
\left[
  \|[X,K]\|_{\mathrm F}^2
  +2\sigma_{\min}(K)^2
    \sum_{\lambda\in\operatorname{spec} X}v(\lambda)
\right],
```

where eigenvalues are counted with multiplicity and $`\sigma_{\min}`$ acts on $`\mathcal R`$. In particular the commutator alone gives a certificate even when $`K`$ is singular. The zero-minimum criterion has a stronger form on the singular boundary. Let $`\mathcal S=\operatorname{ran}K`$ within $`\mathcal R`$. Then $`s_{\min}=0`$ precisely if

1. $`[X,K]=0`$, and
2. every eigenvalue of $`X|_{\mathcal S}`$ belongs to the candidate list $`\{n_1,\ldots,n_k\}`$.

When $`K`$ is invertible the second condition tests all eigenvalues of $`X`$. A positive lower density on a set of nonzero measure implies a positive total entropy rate for every compatible realization.

### Proof of the witness and zero criterion

Let $`\mathcal V`$ be the isometry with block rows $`W_i^{1/2}`$. Define $`P=\mathcal V\mathcal V^\dagger`$, $`Y=\operatorname{diag}(n_i I_{\mathcal R})`$, $`L=\mathcal V K\mathcal V^\dagger`$ and $`E=(I-P)Y\mathcal V`$. The block $`(i,j)`$ of $`[Y,L]`$ equals $`(n_i-n_j)W_i^{1/2}K W_j^{1/2}`$. Inserting the lower bound $`m_\beta`$ on each occupation-weighted temperature difference gives

```math
s\geq 2\omega m_\beta\|[Y,L]\|_{\mathrm F}^2 .
```

The factor two reflects both ordered pairs in the norm. Decomposing the commutator into blocks relative to $`P`$ gives the independent contributions

```math
\|[Y,L]\|_{\mathrm F}^2
=\|[X,K]\|_{\mathrm F}^2+\|EK\|_{\mathrm F}^2
   +\|K E^\dagger\|_{\mathrm F}^2 .
```

Each last term is bounded below by $`\sigma_{\min}(K)^2\|E\|_{\mathrm F}^2`$. For a unit eigenvector $`u`$ of $`X`$ with eigenvalue $`\lambda`$, the weights $`u^\dagger W_i u`$ form a distribution on the $`n_i`$ with mean $`\lambda`$. The identity $`E^\dagger E=\sum_i n_i^2W_i-X^2`$ shows that $`\|Eu\|^2`$ is the variance of that distribution. The second moment is minimized by mixing the two adjacent occupations at the mean. Taking the trace gives the asserted witness.

If a compatible decomposition has zero density, the block identity implies $`[X,K]=0`$ and $`E K=0`$. Since $`X`$ is Hermitian, it commutes with $`K^\dagger`$ as well, and the normality of $`K`$ ensures that $`\mathcal S`$ and its orthogonal complement are invariant under $`X`$. Every eigenvector of $`X`$ in $`\mathcal S`$ has zero occupation variance under the decomposition. Its eigenvalue must therefore be an allowed occupation. Conversely, assign to bath $`i`$ the corresponding real spectral projector of $`X|_{\mathcal S}`$, and use the two extreme weights on $`\ker K`$ to satisfy the remaining moment constraint. The bright and dark subspaces admit real coordinates because $`K`$ is complex symmetric and normal, so its real and imaginary parts can be simultaneously diagonalized by a real orthogonal matrix. All interbath transmissions vanish for this choice because $`K`$ commutes with the bright spectral projectors and annihilates its kernel. Compactness ensures that failure of the two conditions gives a strictly positive minimum.

## An equilibrium spectrum can hide a heat current

For one coordinate, take three candidates with $`n_c<n_0<n_h`$ and some nonzero total spectrum $`A`$. One compatible realization couples only to the middle temperature. Another uses

```math
J_c=A\frac{n_h-n_0}{n_h-n_c},\qquad
J_h=A\frac{n_0-n_c}{n_h-n_c},\qquad J_0=0 .
```

The realizations agree on $`A`$ and $`B=n_0A`$. They thus agree on the device fluctuation–response relation at the middle temperature and on every other fixed-coupling system-only experiment. The first has zero steady entropy production. The second has positive heat transmission and entropy-production density wherever $`A>0`$ and $`G`$ is finite and nonzero. The bounds also identify when system data force positive production in every realization.
