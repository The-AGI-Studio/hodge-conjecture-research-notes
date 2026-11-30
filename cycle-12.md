# Cycle 12 · What products of divisors can reach

We tested which degree-four classes can be made by multiplying divisors in our simple fourfold model and in the earlier product model. In the simple model the products fill one direction and miss both Weil directions, while in the product model they fill fourteen directions and reach both. This shows why the surface-product construction fails on this particular simple example, and the general Hodge conjecture remains open.

## Find all rational divisor classes

A polarization identifies the rational Néron–Severi group with the fixed subspace of the Rosati involution on the rational endomorphism algebra. On the [cycle 10](cycle-10.md) simple model, that algebra is $`\mathbb Q(i)`$. The action of $`i`$ preserves the alternating form of the polarization, so its adjoint is its inverse, $`-i`$. The fixed subspace is therefore $`\mathbb Q`$, and the rational divisor classes are exactly the multiples of the polarization class $`h`$. [Milne, §14, Proposition 14.2](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=67)

An independent coordinate calculation uses the $`28`$ strictly upper-triangular entries of an alternating matrix $`F`$. In the original real period basis, $`F`$ has type $`(1,1)`$ exactly when $`J^T F J=F`$. Since $`J^2=-I`$, this is equivalent to $`J^T F+FJ=0`$. The script compares each radical coefficient and uses exact rational elimination. The simple model has rank $`27`$ and its kernel is spanned by $`h`$. The [cycle 8](cycle-08.md) product has rank $`21`$. A basis of its seven-dimensional kernel consists of the first surface polarization and its two Weil divisors, and the two coordinate divisor classes and two Weil divisors on the elliptic-pair surface. Lefschetz $`(1,1)`$ identifies these rational classes with rational divisor classes. [Deligne, §2(iii)](https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf)

## Multiply the divisors

Use the original period one-forms $`a_j,b_j`$, and write $`e_j=a_j\wedge b_j`$. Then

```math
h=e_1+e_2+e_3+3e_4,\qquad
h^2=2(e_1e_2+e_1e_3+e_2e_3)+6(e_1e_4+e_2e_4+e_3e_4).
```

Thus all simple-model divisor products span precisely $`\mathbb Qh^2`$. The polarization has fourth power $`72`$ times the chosen lattice volume, so $`h^2`$ is nonzero. Each monomial in either Weil vector $`u,v`$ uses one one-form from each coordinate, while each monomial of $`h^2`$ takes both one-forms from two coordinates. The three forms are independent, and $`h\wedge u=h\wedge v=0`$. In particular the divisor-product line intersects the Weil plane only in zero.

For the product model the two surfaces contribute two volume directions and twelve products across the factors, from the three and four divisor directions on the respective surfaces. These fourteen directions span the divisor products and are independent in the lattice basis. The two explicit products in cycle 8 place both Weil directions in this span.

| Model | Rational divisor dimension | Divisor-product dimension in degree four | Dimension after adjoining both Weil directions |
| --- | --- | --- | --- |
| Simple fourfold | 1 | 1 | 3 |
| Cycle 8 product | 7 | 14 | 14 |

## Rerun and failed control

Run `python -B weil_divisor_products.py`. The deliberately wrong run `python -B weil_divisor_products.py --expect-weil-in-simple-span` requires the two Weil directions to leave the simple product span unchanged. It exits unsuccessfully because the dimension grows from one to three.

The calculation concerns products of divisor classes. Markman’s theorem supplies algebraicity of the Weil directions by an argument using other cycles. This calculation does not exhibit those cycles on the simple model. [Markman, §1.6](https://arxiv.org/html/2502.03415v2#S1.SS6)
