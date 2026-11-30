# Cycle 28 · Connecting the Fermat and elliptic-product periods

We tested a straight path between the Fermat starting period and the elliptic-product starting period in our six-dimensional model. The straight path stayed in the polarized period domain, while a detour with the same endpoints left it. This connects the two periods in a known case of the Hodge conjecture and leaves the transport of an algebraic cycle open.

## Write the Fermat plane as a graph

Use the $`K=\mathbb Q(i)`$ frame of [Cycle 20](cycle-20.md). Order the positive coordinates as $`(1,2,5)`$ and the negative coordinates as $`(3,4,6)`$. The form in this order is $`\mathrm{diag}(I_3,-D_-)`$, with $`D_-=\mathrm{diag}(1,3,3)`$. Write the positive plane from [Cycle 26](cycle-26.md) as columns with positive rows $`B`$ and negative rows $`N`$. In the order just specified, they are

```math
B=\begin{pmatrix}
18&0&0\\
0&10+10i&-10\\
0&10&10-10i
\end{pmatrix},
\qquad
N=\begin{pmatrix}
-6&0&0\\
0&2&0\\
0&0&2
\end{pmatrix}.
```

Since $`\det B=5400`$, the plane is the graph of $`Z_F=NB^{-1}`$. To check the inverse step without numerical inversion, use

```math
L=\begin{pmatrix}
-5&0&0\\
0&1-i&1\\
0&-1&1+i
\end{pmatrix},
\qquad LB=15N.
```

Thus $`Z_F=L/15`$. Direct multiplication gives $`L^*D_-L=\mathrm{diag}(25,9,9)`$, where $`L^*`$ is the conjugate transpose.

## Check the full interval

A plane written as the graph of $`Z`$ has restricted Gram matrix $`I_3-Z^*D_-Z`$ in its graph coordinates. A positive three-plane and its negative orthogonal complement specify the marked Weil-type period in this chart. In the fixed field embedding they carry the two opposite complex eigenvalues, with the conjugate embedding determined by reality. [Markman, §4](https://arxiv.org/html/2502.03415v2#S4) · [Burger, Iozzi and Wienhard, §2](https://people.math.ethz.ch/~burger/pub/2007_Hermitian_symmetric_spaces.pdf)

For the straight path set $`Z(t)=(1-t)Z_F`$ for $`0\le t\le1`$. The endpoint at $`t=0`$ is the Fermat plane. The endpoint at $`t=1`$ is the positive coordinate plane, the start of [Cycle 22](cycle-22.md). The three diagonal entries of the restricted form are

```math
1-\frac{(1-t)^2}{9},
\qquad 1-\frac{(1-t)^2}{25},
\qquad 1-\frac{(1-t)^2}{25}.
```

Each is at least $`8/9`$ for the entire interval. The least entry reaches $`8/9`$ at the Fermat endpoint. At halfway the diagonal is $`(35/36,99/100,99/100)`$. The bound comes from the formula over the whole interval, beyond the specific points checked in the script.

**Failed path.** Keep both endpoints and replace $`1-t`$ by $`(1-t)(1+14t)`$. This scalar is $`4`$ at halfway. The Gram diagonal there becomes $`(-7/9,9/25,9/25)`$. The first entry is negative, so this detour leaves the positive domain even though each endpoint is allowed.

## What the connection supplies

This is a path in a fixed rational marking. Each field eigenspace has three holomorphic and three antiholomorphic directions throughout. Its fixed top wedge therefore keeps type $`(3,3)`$, and the two rational Weil directions stay Hodge. The fixed polarization keeps type $`(1,1)`$ as well. Appending the path of Cycle 22 continues that cohomology calculation all the way to the sixfold over the simple fourfold.

The path supplies neither the integral marking of the particular quotient used in Markman's source construction nor admissible order-five translate data on the Fermat quartic. Identifying that quotient and a relative sheaf or cycle still requires geometry. [Markman, §9.3](https://arxiv.org/html/2502.03415v2#S9.SS3)

Run [the exact calculation](weil_period_bridge.py) with `python -B weil_period_bridge.py`. The variant `python -B weil_period_bridge.py --use-detour` exits on the negative midpoint entry.
