# Non-overlapping codes: sharp asymptotics and exact alphabet thresholds

[Combined manuscript (PDF)](integrated/paper.pdf) · [LaTeX and verification instructions](integrated/README.md) · [Review with Gemini](REVIEW.md) · [日本語](README.ja.md)

The paper determines the leading constant for the maximum code size as word length grows and the least alphabet threshold for optimality of a split code at each fixed length. At lengths seven and eight it gives the maximum for every alphabet below the threshold as well.

The earlier construction paper is available as a [PDF](paper.pdf) and on [Zenodo](https://doi.org/10.5281/zenodo.24690063). [Prior results and the published question](related-work.md)

## Companion papers

The main paper gives an all-length construction as word length grows. The threshold paper fixes word length and varies the alphabet size. The second-order paper returns to growing word length and refines the construction's asymptotic density.

- [Exact alphabet threshold](https://github.com/Crazykimwipe/non-overlapping-code-thresholds) · [Version DOI](https://doi.org/10.5281/zenodo.24690071). Determines the least alphabet size beyond which the elementary split construction is optimal at each fixed word length.
- [Positive logarithmic correction](https://github.com/Crazykimwipe/non-overlapping-codes-second-order) · [Version DOI](https://doi.org/10.5281/zenodo.24690069). Gives an explicit construction with a positive logarithmic correction to the limiting density for fixed alphabets.

## Overview

How many different messages can you encode if the beginning of one codeword must never match the end of another, even when the two words are identical? For a fixed alphabet of size $q\ge2$, let $S_n(q)$ denote the largest possible number of length-$n$ words with this property. We give an explicit code at every sufficiently large length and prove

$$
\lim_{n\to\infty}\frac{nS_n(q)}{q^n}=\frac{q-1}{qe}.
$$

For binary words the constant is $1/(2e)$. The construction answers the question Blackburn, Nasr Esfahani, Kreher and Stinson posed about lengths away from powers of two. On their sequence $n_j=\lfloor\sqrt2\,2^j\rfloor$, it gives **5.51% more codewords asymptotically** than the classical zero-run construction optimized separately at each length. Blackburn's 2026 upper bound shows that the new leading constant is optimal. [Published question, Section VII](https://arxiv.org/html/2211.10309v4#S7) · [Classical comparison, Theorem 4.4](https://arxiv.org/html/1804.05371v1#S4) · [Upper bound, Theorem 1](https://arxiv.org/html/2611.21913v2#S1)

The code starts each word with one of a set of short markers. Markers cannot overlap. By choosing how many markers to admit, we can make the probability of a marker at a random position close to $1/n$ at every length. We keep words with an initial marker, exclude all later markers, and forbid endings that could match the beginning of the next codeword. Inclusion–exclusion and a count of the forbidden endings give the factor $(q-1)/(qe)$.

- For fixed $q$, the explicit code attains the constant with error $O_q((\log n)/n)$ in the normalized count. At $n=1{,}448$ the binary count gives $0.18334637$, compared with $0.17540060$ for the optimized classical code.
- A second construction works simultaneously for all $q\ge2$, including alphabets that grow with $n$. Its normalized count differs from $(q-1)/(qe)$ by $O((\log n)/n)$ with an absolute constant. The proof guarantees a sufficiently large marker pool for every $n\ge4096$.

Chee, Kiah, Purkayastha and Wang stated the all-length lower bound for the optimum in 2013. Their proof for a particular code family selects a subsequence. Levy and Yaakobi subsequently calculated how the classical family's leading factor varies with the length. This work supplies an all-length construction, error bounds, and a proof of the strict improvement on the sequence above. This release is a research preprint. [Earlier theorem and proof](https://arxiv.org/html/1209.0236v2#S4.SS2) · [Source history](related-work.md)

## Reproduce the results

Python 3.10 or newer, standard library only. Run from this directory.

```sh
python verify.py
python markers.py 2 1448 --compare
python uniform.py --self-test
python uniform.py 256 4096
python length-seven/verify.py
```

The first checker literally compares all proper prefixes and suffixes in 56 small codes, then checks exact counts against an independent binomial sum. The uniform checker enumerates small marker pools and verifies both their counts and the resulting codes. The length-seven checker combines exact rational bounds with integer optimization. The worked examples in the paper use integer counts before rounding.

Lean 4.19.0 checks the general implication from the marker conditions to non-overlap. The counting arguments and limiting estimates are proved in Sections 2 and 3 of the combined manuscript. With Elan installed, run

```sh
cd formal
lean -DwarningAsError=true MarkerNonOverlap.lean
```

The length-seven result outlined in the [first edition](https://doi.org/10.5281/zenodo.24688725) now has a standalone proof with its full finite computation printed in the note. A further paper derives a positive logarithmic correction and studies the lengths at which the classical code can be optimal. [Alphabet thresholds and finite notes](https://github.com/Crazykimwipe/non-overlapping-code-thresholds) · [Second-order bounds](https://github.com/Crazykimwipe/non-overlapping-codes-second-order)

Naoki Yoshida is the author and takes responsibility for the proofs, computations, and text. The acknowledgments in the combined manuscript describe the use of AI tools.
