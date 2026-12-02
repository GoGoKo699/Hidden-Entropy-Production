# Finite-resolution entropy certification

Consider the [stable reciprocal harmonic model](model-and-bounds.md) with a finite list of distinct positive inverse bath temperatures $`\beta_i`$, known a priori. Work in units $`\hbar=k_{\rm B}=1`$. For positive frequency let $`G=(D-iA)^{-1}`$ be the retarded response, $`A=\sum_i J_i`$, and $`B=\sum_i n_i J_i`$, where $`J_i`$ are the real symmetric positive-semidefinite bath spectra and $`n_i(\omega)=(e^{\beta_i\omega}-1)^{-1}`$. Use the symmetrized noise convention $`S=G(A+2B)G^\dagger`$. Write $`s(\omega)`$ for the entropy-production integrand before multiplication by $`d\omega/(2\pi)`$.

Response and noise available only on a frequency grid can still certify entropy production. The bound below takes explicit calibration error and spectral variation as inputs. The optimization uses the physical spectral matrices directly, so it remains valid when some damping directions are weak or absent.

## Calibration on a frequency cell

Partition a measured band $`[a,b]\subset(0,\infty)`$ into closed cells $`I`$ with disjoint interiors. Let $`\omega_0`$ be the center of a cell and $`h=\max_{\omega\in I}|\omega-\omega_0|`$. Suppose estimates $`\widehat G,\widehat S`$ and deterministic envelopes satisfy

```math
\|G(\omega)-\widehat G\|\le E_G,
\qquad
\|S(\omega)-\widehat S\|\le E_S
\quad (\omega\in I).
```

Here $`\|\cdot\|`$ is the operator norm. For example, combine operator-norm calibration errors $`e_G,e_S`$ at the center with known Lipschitz constants $`L_G,L_S`$ on the cell to obtain $`E_G=e_G+hL_G`$ and $`E_S=e_S+hL_S`$. Known moduli of continuity work in the same way. A simultaneous statistical calibration event gives the same coverage probability for the final interval.

The response estimate may first be symmetrized to $`(\widehat G+\widehat G^{\mathsf T})/2`$, and the noise estimate may be Hermitian symmetrized. Both operations keep the same error bounds because the true spectra have those symmetries.

Suppose $`R=\widehat G^{-1}`$ exists and $`q=\|R\|E_G<1`$. Set

```math
M_R=\frac{\|R\|}{1-q},
\qquad
E_R=\frac{\|R\|^2E_G}{1-q}.
```

A Neumann series gives $`\|G^{-1}\|\le M_R`$ and $`\|G^{-1}-R\|\le E_R`$. Using the Hermitian imaginary part $`\operatorname{Im}T=(T-T^\dagger)/(2i)`$, compute

```math
\widehat A=-\operatorname{Im}R,
\qquad
\widehat B=\tfrac12(R\widehat S R^\dagger-\widehat A),
```

and take

```math
E_A=E_R,
\qquad
E_B=\tfrac12\left[
M_R^2 E_S+E_R\|\widehat S\|(M_R+\|R\|)+E_A
\right].
```

These are uniform bounds for $`\|A-\widehat A\|`$ and $`\|B-\widehat B\|`$ on the cell. The bound for $`B`$ follows by replacing $`S`$ by $`\widehat S`$ and then replacing each copy of $`G^{-1}`$ in turn. Estimates may be projected to real symmetric matrices by Hermitian symmetrization and taking their entrywise real part. Both operations contract the corresponding norm error about the real symmetric true target. Likewise, averaging the response estimate with its transpose enforces reciprocity while preserving its error bound. If stable inversion fails on a cell, the universal interval below applies there. Independently calibrated $`A,B`$ and their envelopes can also be used directly.

## A finite pair of semidefinite programs

Write $`n_i^0=n_i(\omega_0)`$, and define

```math
M_A=\|\widehat A\|+E_A,
\qquad
M_G=\|\widehat G\|+E_G,
\qquad
\delta_n=\max_{i,\omega\in I}|n_i(\omega)-n_i^0|,
\qquad
\Delta_n=\max_{i,j,\omega\in I}|n_i(\omega)-n_j(\omega)|.
```

Let $`Z_i`$ range over real symmetric positive-semidefinite matrices satisfying

```math
\left\|\sum_i Z_i-\widehat A\right\|\le E_A,
\qquad
\left\|\sum_i n_i^0 Z_i-\widehat B\right\|\le E_B+\delta_n M_A .
```

Both norm constraints are pairs of linear matrix inequalities. Any actual bath spectra $`Z_i=J_i(\omega)`$ on the cell satisfy these constraints. For the second one, positivity gives
$`-\delta_n A\preceq\sum_i(n_i^0-n_i)J_i\preceq\delta_n A`$.
Optimize the linear functional

```math
\widehat f(Z)=4\omega_0\sum_i\beta_i
\operatorname{tr}(Z_i\widehat H_i),
\qquad
\widehat H_i=\widehat G(\widehat B-n_i^0\widehat A)\widehat G^\dagger .
```

Let its minimum and maximum be $`\ell_I`$ and $`u_I`$. An empty feasible set means that the supplied calibration and model are inconsistent. Exact optimization values may be replaced by conservative numerical certificates. For example, let $`C_i=4\omega_0\beta_i\operatorname{Re}_{\mathrm{entry}}\widehat H_i`$. Any real symmetric $`U,V`$ with $`U+n_i^0V\preceq C_i`$ for every $`i`$ gives the verified lower bound

```math
\ell_I\ge
\operatorname{tr}(U\widehat A+V\widehat B)
-E_A\|U\|_*-(E_B+\delta_n M_A)\|V\|_*,
```

where $`\|\cdot\|_*`$ is the trace norm. Apply the same rule to $`-C_i`$ and negate to bound $`u_I`$ from above.

The true integrand is

```math
s(\omega)=4\omega\sum_i\beta_i\operatorname{tr}
\left[J_i G(B-n_i A)G^\dagger\right].
```

To bound the error of the frozen objective set

```math
d_i= E_G(2\|\widehat G\|+E_G)M_A\Delta_n
+\|\widehat G\|^2(E_B+n_i^0 E_A+\delta_nM_A),
\qquad
\eta_I=4d\,\beta_{\max} M_A
\left[h M_G^2M_A\Delta_n+\omega_0\max_i d_i\right],
```

with $`d`$ the number of system coordinates. The true $`T_i=B-n_i A`$ obeys $`\|T_i\|\le\Delta_n M_A`$, again by positivity. Replacing $`G`$ and then $`T_i`$ in $`G T_i G^\dagger`$ gives $`\|G T_iG^\dagger-\widehat H_i\|\le d_i`$. Replacing $`\omega`$ by $`\omega_0`$ and using $`\sum_i\operatorname{tr}J_i\le d M_A`$ gives $`|s(\omega)-\widehat f(J(\omega))|\le\eta_I`$.

Consequently $`s(\omega)\in[\max(0,\ell_I-\eta_I),u_I+\eta_I]`$ on the whole cell. The measured-band bounds are the sums of these endpoints weighted by $`|I|/(2\pi)`$. The width is directly computable as the relaxed SDP width plus at most $`2\eta_I`$ per cell before clipping. Each cell permits its own compatible spectra. Realizable spectra on an entire band may obey additional constraints across cells, so a finite-grid interval is an outer certificate.

On a compact band where $`G`$ and $`S`$ are continuous and $`G^{-1}`$ is bounded, the bounds approach the exact integrated endpoints as the calibration errors and maximum cell width tend uniformly to zero. Indeed $`M_A`$ is bounded, so all relaxed feasible tuples are uniformly bounded by their positive sum. At a fixed frequency, a subsequence of optimizers has a limit feasible for the exact moments, while any exact tuple at that frequency is feasible in each corresponding relaxed cell. The objectives converge and $`\eta_I\to0`$, giving pointwise convergence of the two endpoints. Uniform bounds on the data and occupations on the band give dominated convergence. This reasoning also covers a singular damping matrix $`A`$.

## Positive certificate without optimization

When the occupations mix with the response, a direct commutator gives a lower bound. Let $`C=BGA-AGB`$. Stack $`J_i^{1/2}`$ into a block column $`V`$ and set $`Y=\operatorname{diag}(n_i I_d)`$. The following identities then hold

```math
C=V^\dagger[Y,VGV^\dagger]V,
\qquad
\|[Y,VGV^\dagger]\|_F^2
=\sum_{i,j}(n_i-n_j)^2\|J_i^{1/2}GJ_j^{1/2}\|_F^2 .
```

By reciprocity, the entropy integrand is bounded below by $`2\omega m(\omega)`$ times the second expression, where $`m(\omega)=\min_{i\ne j}(\beta_i-\beta_j)/(n_j-n_i)>0`$. This uses the reciprocal pairwise transmission $`4\|J_i^{1/2}GJ_j^{1/2}\|_F^2`$. Since $`\|V\|^2=\|A\|`$, one obtains

```math
s(\omega)\ge
2\omega m(\omega)\frac{\|C\|_F^2}{\|A\|^2},
```

with value zero if $`A=0`$. Let $`\widehat C=\widehat B\widehat G\widehat A-\widehat A\widehat G\widehat B`$. Use a reciprocal estimate $`\widehat G^{\mathsf T}=\widehat G`$ and real symmetric estimates $`\widehat A,\widehat B`$. The same telescoping argument gives

```math
\|C-\widehat C\|_F\le
\Delta_C=2\sqrt{d}\left[E_B M_G M_A
+\|\widehat B\| E_G M_A
+\|\widehat B\|\|\widehat G\| E_A\right].
```

In the reciprocal real model the two products are transposes of each other, so the bound for one gives the other. A whole-cell lower endpoint is therefore
$`\inf_{\omega\in I} (2\omega m(\omega))\cdot(\|\widehat C\|_F-\Delta_C)_+^2/M_A^2`$, interpreted as zero when $`M_A=0`$. This certificate uses neither an eigenvalue cutoff nor an inverse of $`A`$. It can be combined with the SDP by taking the larger lower endpoint.

## Unmeasured frequencies

A universal upper endpoint follows from the optical identity. The matrix $`K=A^{1/2}G A^{1/2}`$ satisfies $`K-K^\dagger=2iKK^\dagger`$, so $`I+2iK`$ is unitary and $`\|K\|\le1`$. The sum of the pairwise transmissions over unordered distinct pairs is at most $`2\|K\|_F^2\le 2d`$. With $`\Delta\beta=\beta_{\max}-\beta_{\min}`$ and $`\beta_* =\beta_{\min}`$, this yields

```math
0\le s(\omega)\le 2d\,\Delta\beta\,\frac{\omega}{e^{\beta_*\omega}-1}.
```

Thus the total contribution outside $`[a,b]`$ is at most

```math
\frac{d\,\Delta\beta}{\pi}
\left[
\frac{a}{\beta_*}
+
\left(\frac{b}{\beta_*}+\frac1{\beta_*^2}\right)
\frac{e^{-\beta_*b}}{1-e^{-\beta_*b}}
\right].
```

The first term uses $`e^x-1\ge x`$, while the second integrates an exponential envelope. The same universal density bound can be used on uncalibrated cells, or to cap the upper SDP endpoint on calibrated cells.

## Obtaining the calibration from finite time records

For a time-domain implementation, suppose a causal response kernel $`g`$ and a stationary symmetrized correlation kernel $`s_q`$ have transforms

```math
G(\omega)=\int_0^\infty e^{i\omega t}g(t)\,dt,
\qquad
S(\omega)=\int_{-\infty}^{\infty} e^{i\omega t}s_q(t)\,dt .
```

Known finite first absolute time moments $`\int |t|\,\|g(t)\|\,dt`$ and $`\int |t|\,\|s_q(t)\|\,dt`$ give frequency Lipschitz constants for the two transforms, by $`|e^{i\omega t}-e^{i\omega' t}|\le |t||\omega-\omega'|`$. To bound the calibration error from time data, truncate each integral to its measured interval. For a kernel $`k`$ on a measured interval of length $`L_t`$, use uniform left quadrature with step $`\Delta t`$. If its samples have operator-norm error at most $`e_t`$, it is bounded by $`M_t`$ and Lipschitz with constant $`L_k`$ there, and the omitted absolute tail is at most $`E_{\mathrm{tail}}`$, then the Fourier estimate has error at most

```math
E_{\mathrm{tail}}+L_t e_t+
\tfrac12 L_t\Delta t(L_k+b M_t)
\quad (0\le\omega\le b).
```

This bound adds the truncated tail, the sample errors and the quadrature error for $`e^{i\omega t}k(t)`$. It applies to $`L_t=T`$ for a causal record on $`[0,T]`$ and to $`L_t=2T`$ for a two-sided stationary record. A known matrix-norm confidence envelope for the time samples can replace the deterministic $`e_t`$. This construction identifies the record length, resolution and independently calibrated regularity that enter the entropy certificate.
