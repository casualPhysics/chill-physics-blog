Edelstein's network (Edelstein 1970; Feinberg, *Foundations of Chemical Reaction Network Theory*, network 5.2) is

<div>
$$A \;\underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}}\; 2A, \qquad A + B \;\underset{k_{-2}}{\overset{k_2}{\rightleftharpoons}}\; C \;\underset{k_{-3}}{\overset{k_3}{\rightleftharpoons}}\; B$$
</div>

with Feinberg's rate constants $k_1 = 8.5$, $k_{-1} = k_2 = k_{-2} = k_3 = 1$, $k_{-3} = 0.2$. Under mass action,

<div>
$$\begin{aligned}
\dot a &= k_1 a - k_{-1} a^2 - (k_2 a b - k_{-2} c) \\
\dot b &= -(k_2 a b - k_{-2} c) + (k_3 c - k_{-3} b) \\
\dot c &= (k_2 a b - k_{-2} c) - (k_3 c - k_{-3} b)
\end{aligned}$$
</div>

Since $\dot b + \dot c = 0$, the quantity $T = b + c$ is conserved, and each stoichiometric compatibility class is a plane $b + c = T$ in concentration space.

## Computing the locus

An equilibrium is a point where all three rates vanish. The three equations are not independent (the last two sum to zero), so the equilibrium set is a curve, not isolated points. Fix $a$. The remaining two conditions are *linear* in $(b, c)$:

<div>
$$\begin{pmatrix} k_2 a & -k_{-2} \\ -k_{-3} & k_3 \end{pmatrix} \begin{pmatrix} b \\ c \end{pmatrix} = \begin{pmatrix} k_1 a - k_{-1} a^2 \\ k_1 a - k_{-1} a^2 \end{pmatrix}$$
</div>

so

<div>
$$b(a) = \frac{(k_3 + k_{-2})(k_1 a - k_{-1} a^2)}{k_2 k_3\, a - k_{-2} k_{-3}}, \qquad c(a) = \frac{(k_2 a + k_{-3})(k_1 a - k_{-1} a^2)}{k_2 k_3\, a - k_{-2} k_{-3}}.$$
</div>

Both are positive exactly for $k_{-2}k_{-3}/(k_2 k_3) < a < k_1/k_{-1}$, i.e. $0.2 < a < 8.5$. The locus of equilibria is the curve $a \mapsto (a, b(a), c(a))$ over that interval, plus the isolated equilibrium at the origin. The curve starts on the $c_A$ axis at $(8.5, 0, 0)$, the equilibrium of $A \rightleftharpoons 2A$ on its own, and runs off to infinity as $a \to 0.2$.

The equilibria of a given class are the points where this curve pierces the plane $b + c = T$, that is, the roots of $b(a) + c(a) = T$. Plotting $T(a) = b(a) + c(a)$ against $a$ turns the question "how many equilibria in class $T$?" into "how many times does a horizontal line cut this curve?". The answer is three for $29.8 < T < 30.7$ and one otherwise, a narrow window at these rate constants. At $T = 30$ the three roots are $a = 1$, $1.64$, $3.66$: the outer two are stable, the middle one is a saddle.

## Interactive

Drag the slider to move the plane $b + c = T$ through the locus. Filled dots are stable equilibria, hollow dots are saddles.

<iframe src="edelstein-equilibrium-locus/locus3d.html" style="width:100%;height:620px;border:1px solid #ddd;border-radius:6px;" loading="lazy" title="Interactive locus of equilibria"></iframe>

<p><a href="edelstein-equilibrium-locus/locus3d.html">Open the interactive figure full-screen</a>.</p>

## Static versions

<figure><img src="edelstein-equilibrium-locus/edelstein-locus.png" alt="Locus of equilibria, 3D and folded onto T(a)"><figcaption>Left: the locus and the plane $b + c = 30$. Right: $T(a)$ along the locus; the dashed line is the class $T = 30$.</figcaption></figure>

<figure><img src="edelstein-equilibrium-locus/edelstein-switch.png" alt="Bistable switch: steady-state A against k1"><figcaption>The same network as a switch: steady-state $[A]$ against the autocatalysis rate $k_1$ at $T = 30$. Bistable only for $8.37 < k_1 < 8.55$.</figcaption></figure>

*Page, figures and code generated with Claude Code; equilibria and eigenvalues checked numerically against Feinberg's values.*
