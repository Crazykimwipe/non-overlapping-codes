# Non-overlapping codes at every block length

For a fixed alphabet of size \(q\ge 2\), let \(S_n(q)\) be the largest size of a length-\(n\) code in which no nonempty proper prefix of any word equals a suffix of any word, including itself. The question concerns the leading factor in \(S_n(q)\,n/q^n\). The distinction between a subsequence of lengths and every sufficiently large length is essential here.

## The published question and the binary comparison

Blackburn, Nasr Esfahani, Kreher and Stinson proved a subsequence lower bound of \(1/(2e)\) in Theorem 35. The final paragraph of Section VII asks for a construction improving on their binary codes away from powers of two. Their example is \(n=\lfloor 2^{(a+1)/2}\rfloor\). Taking \(a=2j\) gives the off-power sequence \(n_j=\lfloor\sqrt{2}\,2^j\rfloor\). Taking \(a=2j+1\) gives a power of two. The paper appeared online in 2023 and in the April 2024 issue of *IEEE Transactions on Information Theory*. [Section VII](https://arxiv.org/html/2211.10309v4#S7), [journal article](https://doi.org/10.1109/TIT.2023.3304712).

Levy and Yaakobi's Theorem 4.4 gives the asymptotic cardinality of the optimized classical zero-run construction at each logarithmic phase. Substituting \(q=2\) and \(\log_2 n_j-\lceil\log_2 n_j\rceil\to-1/2\) gives \(e^{-1/\sqrt{2}}/(2\sqrt{2})=0.1743261076\ldots\). The proposed marker construction attains \(1/(2e)=0.1839397206\ldots\) along the same sequence. This is a strict asymptotic improvement for the even-\(a\) case of the question. [Levy and Yaakobi, Theorem 4.4 and Figure 1](https://arxiv.org/html/1804.05371v1#S4).

For any fixed \(q\), their minimum classical phase constant is \(q^{-q/(q-1)}\ln q\). The sharp all-length constant exceeds it by a factor \((q-1)q^{1/(q-1)}/(e\ln q)\). These ratios grow as \(q/(e\ln q)\) when the fixed alphabet sizes are subsequently taken large. [Levy and Yaakobi, Theorem 4.4 and Appendix B](https://arxiv.org/html/1804.05371v1#S4).

## The earlier liminf statement

Chee, Kiah, Purkayastha and Wang already stated \(\liminf_{n\to\infty} nS_n(q)/q^n\ge(q-1)/(qe)\) in their 2013 Theorem 1.1. Theorem 4.2 states the same lower bound for their particular zero-run construction. Its proof sets \(n=\lceil c\alpha_k^k\rceil\) and optimizes over a fixed \(c\). This supplies a subsequence lower bound. The binary phase calculation above gives a direct obstruction to the stated Theorem 4.2. The proposed construction supplies the missing all-length lower bound for the **optimum** in Theorem 1.1. [Published paper, pp. 4669 and 4672](https://personal.ntu.edu.sg/hmkiah/docs/papers/cbfcode.pdf), [arXiv proof, Section IV-B](https://arxiv.org/html/1209.0236v2#S4.SS2).

## Upper bound and construction precedents

Blackburn's November 21, 2026 preprint, Theorem 1, bounds the normalized maximum from above by \((q-1)/(qe)+O_q(n^{-1/4})\). Its introduction records a matching construction on an infinite sequence. Combined with an all-length lower bound, this yields the limit of the optimum. Blackburn's result supplies the upper bound and the sharp limsup constant. [Blackburn, Introduction and Theorem 1](https://arxiv.org/html/2611.21913v2#S1).

The uniform theorem uses Blackburn's finite inequality (20) with truncation parameter \(\lceil n^{3/4}/\sqrt q\rceil\). This gives a normalized upper error \(O(n^{-1}+q^{-1/2}n^{-1/4})\) with an absolute constant. The manuscript supplies the explicit construction and its uniform lower error. [Blackburn v2, Section 3.4, equation (20)](https://arxiv.org/html/2611.21913v2#S3.SS4).

Chee v2, Theorem I.1, fixes the length \(n\) and proves that the best split \(I^{n-1}J\) is exactly optimal for all sufficiently large \(q\). Theorem II.6 characterizes equality in Levenshtein's bound. These results concern a different asymptotic regime from Blackburn v2, Theorem 1, which fixes \(q\) and lets \(n\) grow. [Chee v2, Theorems I.1 and II.6](https://arxiv.org/html/2611.28776v2).

Levenshtein's 2004 Section 4 distinguishes the classical all-length and subsequence bounds in Theorem 9, constructs codes using sets of synchronizing suffixes in Theorem 11, and credits the generating function for non-overlapping pattern avoidance to his 1970 work. Blackburn's 2015 Construction 2 uses a selected prefix set, and the proof of Theorem 8 tunes its size to control rounding. Wang and Wang later gave the corresponding explicit avoidance count for patterns of several lengths. These works establish precedents for both multiple markers and their enumeration. [Levenshtein, Section 4](https://www.keldysh.ru/papers/2003/source/article/golomb4.pdf#page=11), [Blackburn, Section 5](https://arxiv.org/html/1303.1026v3#S5), [Wang and Wang, Section IV](https://arxiv.org/html/2108.06934v1#S4).

Searches through December 1, 2026 covered alternate terms including cross-bifix-free, mutually uncorrelated, strongly regular and solid codes, the exact 2024 question, the 2013 liminf, and papers citing the 2026 upper bound. The examined works yielded no earlier construction attaining the sharp factor at every length. Recent papers by Chee and by Wu and Peng study the alphabet-size threshold for a fixed block length. Publication priority beyond the examined sources remains unverified. [Chee, Theorem 1](https://arxiv.org/html/2611.28776v2), [Wu and Peng](https://hexagonmath.org/2611.01321v1).
