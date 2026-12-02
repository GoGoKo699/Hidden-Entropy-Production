# Noncommuting bath spectra can lower the entropy minimum

Two coupled oscillator coordinates and three known bath temperatures suffice for a strict separation. Restricting the admissible bath spectra to commute raises the smallest entropy production compatible with the same system response and noise. The separation has a closed form at one frequency and persists on a band for smooth physical spectra.

Use the [entropy conventions and matrix optimization](model-and-bounds.md), in units $`\hbar=k_{\mathrm B}=1`$. In the ordering used here $`n_1<n_2<n_3`$, so bath 1 is the coldest. At positive frequency $`\omega`$, the rate density $`s(\omega)`$ is integrated against $`d\omega/(2\pi)`$.

## Exact endpoint at one frequency

At $`\omega=1`$, take $`\beta_i=\log(1+1/i)`$ for $`i=1,2,3`$, so $`n=(1,2,3)`$. Choose the total damping $`A=I`$ and the normalized noise occupation and response

```math
X=\operatorname{diag}(3/2,5/2),\qquad
K=(D-iI)^{-1}=\frac{D+iI}{3},\qquad
D=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
```

The real symmetric weights $`W_i`$ must be positive with $`\sum_i W_i=I`$ and $`\sum_i n_i W_i=X`$. Fixing the middle weight $`W=W_2`$ gives

```math
W_1=(3I-X-W)/2,\qquad W_3=(X-I-W)/2.
```

Write $`F_i=\beta_i\operatorname{Re}_{\mathrm{entry}}[K(X-n_iI)K^\dagger]`$ and $`Q=(F_1+F_3)/2-F_2`$. Since $`s=4\sum_i\operatorname{tr}(W_i F_i)`$, minimizing $`s`$ amounts to maximizing $`\operatorname{tr}(QW)`$. More explicitly,

```math
Q=\frac{c_1}{9}\begin{pmatrix}11/2&-1\\-1&13/2\end{pmatrix}
  +\frac{c_0}{3}I,\qquad
c_1=\frac{\beta_1+\beta_3}{2}-\beta_2,\qquad
c_0=2\beta_2-\frac{\beta_1+3\beta_3}{2}.
```

Here $`c_1>0`$ by strict convexity of $`\log(1+1/n)`$, and $`c_0>0`$ by strict concavity of $`n\log(1+1/n)`$. Thus $`Q_{12}<0`$, $`Q_{11},Q_{22}>|Q_{12}|`$, and $`|Q_{12}|/\operatorname{tr}Q<1/12`$.

If all three weights commute with each other, they commute with their weighted sum $`X`$. Its diagonal entries differ, so each weight is diagonal. Both entries of $`W`$ are at most $`1/2`$ by positivity of $`W_1,W_3`$. Both entries of $`Q`$ on the diagonal are positive. The best commuting choice is therefore $`W=I/2`$.

For the unrestricted minimum, write $`W=\left(\begin{smallmatrix}x&z\\z&y\end{smallmatrix}\right)`$. The three positivity constraints are equivalent to

```math
0\le x,y\le\tfrac12,\qquad
z^2\le\min\{xy, (\tfrac32-x)(\tfrac12-y), (\tfrac12-x)(\tfrac32-y)\}.
```

At fixed $`x,y`$, take $`z`$ with the sign of $`Q_{12}`$ and the largest permitted magnitude. For $`x\ge y`$ the active determinant cap is the smaller of $`\sqrt{xy}`$ and $`\sqrt{(1/2-x)(3/2-y)}`$. Raising $`y`$ toward $`x`$ increases the first cap and decreases the second at slope of magnitude at most $`1/2`$. Hence the best objective at fixed $`x`$ strictly increases with $`y`$, since $`Q_{22}>|Q_{12}|`$. Interchanging the roles of $`x,y`$ uses $`Q_{11}>|Q_{12}|`$ and gives the same conclusion. The optimum has $`x=y=t`$.

Set $`q=|Q_{12}|`$, $`T=\operatorname{tr}Q`$, and $`R=\sqrt{T^2-4q^2}`$. The resulting objective is

```math
Tt+2q\min\{t,\sqrt{(3/2-t)(1/2-t)}\}.
```

The branches meet at $`t=3/8`$. The first branch increases, and the second is strictly concave and reaches its maximum at $`t=1-T/(2R)\in(3/8,1/2)`$. Thus

```math
W_{\star}=
\begin{pmatrix}
1-T/(2R) & Q_{12}/R \\
Q_{12}/R & 1-T/(2R)
\end{pmatrix},\qquad
s_{\mathrm{comm}}-s_{\min}=2(T-R)>0.
```

The commuting density is approximately $`0.2252583934`$ and the unrestricted minimum is approximately $`0.2226086831`$. The explicit optimizer is noncommuting because it has a nonzero off-diagonal entry in the eigenbasis of $`X`$.

## Physical continuum with a strict integrated gap

Choose a common total damping $`A(\omega)=a(\omega)I`$, with

```math
a(\omega)=\frac{25\omega}{(4+\omega^2)^2}.
```

This spectrum has a finite static counterterm and finite noise power after including the thermal factors. The scalar causal friction has time kernel $`\gamma(t)=\tfrac{25}{16}(1+2t)e^{-2t}`$ for $`t\ge0`$. This follows by the cosine transform with density $`2a(\omega)/(\pi\omega)`$. Its Laplace transform is

```math
\Gamma(\zeta)=\frac{25(\zeta+4)}{16(\zeta+2)^2}.
```

Use mass $`3I`$ and stiffness $`V=(35/16)I+D\succ0`$ in the shifted-oscillator Hamiltonian. The response is

```math
G(\omega)=\big[V-3\omega^2 I-i\omega\Gamma(-i\omega)I\big]^{-1}.
```

For $`\operatorname{Re}\zeta>0`$, the real part of $`\Gamma(\zeta)`$ is positive by its integral with kernel $`\zeta/(\zeta^2+\omega^2)`$. In each normal mode of stiffness $`v>0`$, the equation $`3\zeta^2+v+\zeta\Gamma(\zeta)=0`$ would imply $`3\zeta+v/\zeta+\Gamma(\zeta)=0`$, whose real part is strictly positive in that half plane. On the imaginary axis at nonzero frequency, $`\operatorname{Re}\Gamma(-i\omega)=a(\omega)/\omega>0`$. At $`\zeta=0`$ the inverse response is $`V`$. Thus the rational response has all poles in the open left half plane. At $`\omega=1`$ we have $`a(1)=1`$ and $`-i\Gamma(-i)=13/16-i`$, recovering the pointwise response above.

Use the same three fixed $`\beta_i`$ and set at each frequency

```math
X(\omega)=\operatorname{diag}\left(\frac{n_1+n_2}{2},\frac{n_2+n_3}{2}\right),\qquad
W_2(\omega)=(1/2-2e(\omega)^2)I+e(\omega)\begin{pmatrix}0&1\\1&0\end{pmatrix}.
```

Take $`e(\omega)`$ smooth, nonpositive, compactly supported around $`1`$, and small in magnitude. Set $`J_i=aW_i`$, with

```math
W_1=\frac{n_3I-X-(n_3-n_2)W_2}{n_3-n_1},\qquad
W_3=\frac{X-n_1I-(n_2-n_1)W_2}{n_3-n_1}.
```

These weights meet both moment constraints exactly. For $`|e|\le1/4`$, $`W_2`$ is positive. The two diagonal entries of $`W_1`$ are nonnegative, and, on writing $`p=n_3-n_2`$ and $`r=n_2-n_1`$, its determinant times $`(p+r)^2`$ is $`pr e^2+4p^2 e^4`$. The determinant for $`W_3`$ is obtained by exchanging $`p,r`$. Thus all spectra are smooth and positive semidefinite for $`\omega>0`$. Each is realized by an independent continuum of oscillators with coupling amplitude given by its spectral square root in the continuum normalization of the model. Their sum is $`A`$, so the retarded self-energy and counterterm are common. Their weighted sum is $`A^{1/2}XA^{1/2}`$, so the system noise and the full system process are common as well.

For any positive frequency the best commuting weights again use $`W_2=I/2`$. To see this, the positivity caps are $`W_{2,11},W_{2,22}\le 1/2`$ for diagonal $`W_2`$. The coefficient of $`-W_2`$ in the affine cost is

```math
Q(\omega)=\frac{n_3-n_2}{n_3-n_1}F_1
          +\frac{n_2-n_1}{n_3-n_1}F_3-F_2.
```

It is positive by the convexity in $`n`$ of $`\beta(n)(X-nI)`$ and congruence with $`K`$. For $`W_2`$ as above, the gain in $`\operatorname{tr}(QW_2)`$ compared with $`I/2`$ is $`2eQ_{12}-2e^2\operatorname{tr}Q`$. At $`\omega=1`$ we have $`Q_{12}<0`$. Continuity makes the gain strictly positive wherever a sufficiently small supported negative $`e`$ is nonzero in a sufficiently small neighborhood of $`1`$. This proves the strict integrated gap using a stable device and smooth, fully compatible bath spectra.

The [verifier](../verification/README.md) evaluates a smooth bump of peak magnitude $`0.01`$ supported on $`[0.98,1.02]`$. The rate of that feasible noncommuting decomposition is lower than the best commuting rate by approximately $`2.5598721\times10^{-6}`$. This is a numerical lower bound on the gap between the two continuum optima, since the example only requires a feasible noncommuting decomposition on the band.
