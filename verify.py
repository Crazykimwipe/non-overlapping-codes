"""Independent finite checks of the marker construction and its exact counts."""

from itertools import islice, product
from math import comb

from markers import best_classical, choose_parameters, classical_size, code_size, terminal_counts


def direct_check(q, n, k, t):
    m = 2 * k + 1
    payloads = islice(product(range(q), repeat=k - 1), t)
    markers = {(0,) * k + (1,) + u + (1,) for u in payloads}
    prefixes = {h[:j] for h in markers for j in range(1, m)}
    if prefixes & {h[-j:] for h in markers for j in range(1, m)}:
        raise AssertionError("marker overlap")
    minimal = {v for v in prefixes if all(v[-j:] not in prefixes for j in range(1, len(v)))}
    for j, count in terminal_counts(q, k, t).items():
        assert sum(len(v) == j for v in minimal) == count
    assert len(minimal) == sum(terminal_counts(q, k, t).values())

    code = []
    for h in markers:
        for tail in product(range(q), repeat=n - m):
            word = h + tail
            if any(word[i:i+m] in markers for i in range(1, n - m + 1)):
                continue
            if any(word[-j:] in prefixes for j in range(1, m)):
                continue
            code.append(word)
    for length in range(1, n):
        starts = {word[:length] for word in code}
        ends = {word[-length:] for word in code}
        assert starts.isdisjoint(ends), (q, n, k, t, length)
    assert len(code) == code_size(q, n, k, t), (q, n, k, t)
    return len(code)


def inclusion_exclusion(q, length, m, t):
    # Choose j nonintersecting windows, their marker words, and all free letters.
    return sum((-t)**j * comb(length - (m - 1)*j, j) * q**(length - m*j)
               for j in range(length // m + 1))


def main():
    cases = words = 0
    for q, k, lengths in ((2, 1, range(5, 15)), (2, 2, range(9, 16)),
                          (2, 3, range(13, 18)), (3, 2, range(9, 13))):
        for t in range(1, q**(k - 1) + 1):
            for n in lengths:
                words += direct_check(q, n, k, t)
                cases += 1
    print(f"Literal prefix/suffix and size checks: {cases} codes, {words} codewords")

    for q in (2, 3, 4):
        for n in (q**4, q**4 + 1, 2*q**4 - 1, q**5):
            k, t = choose_parameters(q, n)
            m, tail = 2*k + 1, n - (2*k + 1)
            assert 1 <= t <= q**(k - 1)
            # Direct binomial sums use no recurrence for word avoidance.
            total = inclusion_exclusion(q, tail, m, t)
            for j, count in terminal_counts(q, k, t).items():
                total -= count * inclusion_exclusion(q, tail - j, m, t)
            assert code_size(q, n, k, t) == t * total
    print("Exact binomial-sum checks: 12 parameter sets")

    for q in (2, 3):
        for n in range(3, 10):
            sizes = []
            for k in range(1, n - 1):
                body = product(range(q), repeat=n-k-2)
                free = sum(all(w[i:i+k] != (0,)*k for i in range(len(w)-k+1)) for w in body)
                sizes.append((q-1)**2 * free)
                assert sizes[-1] == classical_size(q, n, k)
            assert best_classical(q, n)[1] == max(sizes)
    print("Classical comparison checked by literal run avoidance in two alphabets")


if __name__ == "__main__":
    main()
