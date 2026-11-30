# Largest non-overlapping codes of length seven

A code is non-overlapping if no nonempty proper prefix of a codeword is a suffix of any codeword, including itself. Let $S_7(q)$ be the largest size of such a code of length seven over an alphabet of size $q$. The Blackburn code $I^6J$, for a partition of the alphabet into $I$ and $J$, yields

$$
B_7(q)=\max_{1\le a<q} a^6(q-a).
$$

**Theorem.** For every integer $q\ge 2$ outside the table, $S_7(q)=B_7(q)$. The least alphabet size from which equality always holds is $q_0(7)=12$.

| $q$ | $B_7(q)$ | $S_7(q)$ | Maximizing left cardinalities $(\ell_1,\ldots,\ell_6)$ |
| ---: | ---: | ---: | :--- |
| 2 | 1 | 5 | $(1,0,1,0,2,0)$ |
| 3 | 64 | 99 | $(2,1,0,0,0,0)$ |
| 4 | 729 | 829 | $(3,1,0,0,0,0)$ |
| 5 | 4,096 | 4,181 | $(4,1,0,0,0,0)$ |
| 10 | 531,441 | 536,750 | $(8,3,0,0,0,0)$ |
| 11 | 1,062,882 | 1,068,028 | $(9,2,0,0,0,0)$ |

## Reduction to finitely many partitions

In the nested partition construction, the sets of length $i$ form a disjoint union
$W_i=\bigsqcup_{j=1}^{i-1}L_jR_{i-j}$ for $2\le i\le 7$, with $W_1$ the alphabet and $W_i=L_i\sqcup R_i$ for $1\le i<7$. Every such construction gives a non-overlapping code $W_7$, and every maximum code arises this way. Thus with $\ell_i=|L_i|$, $r_i=|R_i|$ and $w_i=|W_i|$, we can maximize $w_7$ over the integer splits

$$
w_1=q,\qquad
w_i=\sum_{j=1}^{i-1}\ell_j r_{i-j}\quad(2\le i\le7),\qquad
0\le\ell_i\le w_i,\quad r_i=w_i-\ell_i\quad(i<7).
$$

Each feasible sequence of cardinalities is realized by recursively choosing subsets $L_i\subseteq W_i$ of the prescribed sizes. Reversing the codewords exchanges the two sides, so we can take $a=\ell_1\ge b=r_1>0$. A zero first part gives $w_7=0$. [Chee, Proposition II.2 and Section II-B](https://arxiv.org/html/2611.28776v2#S2.SS2).

Chee's skew-partition theorem gives $w_7\le B_7(q)$ when $6a\ge5q$. It suffices to search the moderate splits with $q/2\le a<5q/6$. Wu and Peng's Theorem 1 gives $S_7(q)=B_7(q)$ for $q\ge4\cdot7\cdot6=168$. If a moderate partition attains $S_7(q)$ for $q\ge14$, their Lemma 4 bounds its normalized size by $D$.

$$
\frac{S_7(q)}{q^7}\le D,\qquad
D=\frac{6^6}{7^7}-\frac{1}{96\cdot7\cdot6^2}.
$$

Consequently $B_7(q)>Dq^7$ rules out a moderate maximizer and proves equality for that $q$. The strict test leaves open any case at equality. [Chee, Theorem III.2](https://arxiv.org/html/2611.28776v2#S3.SS1) and [Wu and Peng, Theorem 1 and Lemma 4](https://hexagonmath.org/pdf/2611.01321v1).

## Exact optimization for a moderate split

Fix $a,b$ and $x=\ell_2$ with $0\le x\le ab$. Write

$$
y=ab-x,\qquad z=ay+bx,\qquad
u=\ell_3,\quad 0\le u\le z,\qquad
k=az+xy,\qquad d=b-a.
$$

Then $r_2=y$, $r_3=z-u$, and $w_4=k+du$. At level six the contribution to $w_7$ is $a r_6+b\ell_6$. Since $a\ge b$, we may set $\ell_6=0$. Substituting $r_6=w_6$ gives

$$
w_7=(a^2+x)r_5+(ab+y)\ell_5
     +(ax+u)r_4+(ay+z-u)\ell_4+au(z-u).
$$

For any fixed earlier levels, assigning all of $W_5$ to the side with greater coefficient replaces the first two terms by $T w_5$, where $T=\max(a^2+x,ab+y)$. Use the recurrence
$w_5=a r_4+b\ell_4+x(z-u)+uy$ to obtain

$$
w_7=(a(T+x)+u)r_4+(bT+ay+z-u)\ell_4+H(u),
\qquad H(u)=(Tx+au)(z-u)+Tuy.
$$

For fixed $u$, this expression is affine in $\ell_4$ because $r_4=w_4-\ell_4$. An endpoint gives a maximum. The sizes resulting from assigning all of $W_4$ to the right and to the left, respectively, are

$$
\begin{aligned}
F_R(u)&=(a(T+x)+u)(k+du)+H(u),\\
F_L(u)&=(bT+ay+z-u)(k+du)+H(u).
\end{aligned}
$$

The quadratic coefficients are $b-2a$ and $-b$, respectively, and both are negative. For a polynomial $-A u^2+Bu+C$ with $A>0$, an integer maximizer in $[0,z]$ is the nearest integer to $B/(2A)$, clamped to $[0,z]$. Completing the square proves this rule, including ties. The verifier computes the nearest integer by $\lfloor(B+A)/(2A)\rfloor$, keeping the entire search exact.

## Verification

Run `python verify.py` from the directory containing the [verifier](verify.py). The code checks every $2\le q<168$, using the strict rational comparison above or an exact search over all moderate $a$, all $x$, and both choices for level four. It performs the exact search for 48 alphabet sizes, with largest $q=81$, and recomputes the maximizing witnesses by the original recurrence. Taking the larger of the moderate maximum and $B_7(q)$ gives the table. The largest $q$ with $S_7(q)>B_7(q)$ is $11$, which proves the threshold.
