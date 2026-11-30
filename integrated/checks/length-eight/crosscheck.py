"""Independent finite checks for the length-eight quadratic reduction."""

from itertools import product
from random import Random

from verify import best_for_lower, partition_size, quadratic_candidates, where_nonnegative


def all_high_endpoints(q, left):
    """Evaluate every assignment of levels 5,6,7 to full left or full right."""
    partial_results = []
    for endpoints in product((False, True), repeat=3):
        l = [0, *left]
        r = [0, q - l[1]]
        for level in range(2, 8):
            width = sum(l[j] * r[level - j] for j in range(1, level))
            if level >= 5:
                l.append(width if endpoints[level - 5] else 0)
            r.append(width - l[level])
        partial_results.append(sum(l[j] * r[8 - j] for j in range(1, 8)))
    return max(partial_results)


def direct(a, b, x):
    y = a * b - x
    z = a * y + b * x
    best = 0
    for u in range(z + 1):
        width = a * (z - u) + b * u + x * y
        for h in range(width + 1):
            size = all_high_endpoints(a + b, (a, x, u, h))
            best = max(best, size)
    return best


def dense_quadratic_check(a, b, x):
    """Enumerate all u and the two integers around the l4 vertex independently.

    The objective along l4 for a fixed endpoint assignment at higher levels
    has leading coefficient -1. Recover its linear coefficient directly from
    the original partition recurrence rather than the expanded formulas.
    """
    y = a * b - x
    z = a * y + b * x
    best, witness = -1, None
    for u in range(z + 1):
        w4 = a * (z - u) + b * u + x * y
        for left5, left6, left7 in product((False, True), repeat=3):
            def score(h):
                w5 = a * (w4 - h) + b * h + x * (z - u) + y * u
                l5 = w5 if left5 else 0
                w6 = a * (w5 - l5) + b * l5 + x * (w4 - h) + y * h + u * (z - u)
                l6 = w6 if left6 else 0
                w7 = (a * (w6 - l6) + b * l6 + x * (w5 - l5) + y * l5
                      + u * (w4 - h) + (z - u) * h)
                left = (a, x, u, h, l5, l6, w7 if left7 else 0)
                return partition_size(a + b, left), left

            s0, initial = score(0)
            if w4:
                s1, _ = score(1)
                d = 1 + s1 - s0
                h = min(w4, max(0, d // 2))
                attained, left = score(h)
            else:
                attained, left = s0, initial
            if attained > best:
                best, witness = attained, left
    return best, witness


def main():
    for constant in range(-6, 7):
        for slope in range(-4, 5):
            lo, hi = where_nonnegative(-4, 6, constant, slope)
            expected = [u for u in range(-4, 7) if constant + slope * u >= 0]
            assert list(range(lo, hi + 1)) == expected
    for quad in range(-3, 4):
        for linear in range(-8, 9):
            for lo in range(-3, 3):
                for hi in range(lo, 6):
                    for step in range(1, 4):
                        vals = quadratic_candidates(quad, linear, lo, hi, step)
                        score = lambda u: quad * u * u + linear * u
                        assert max(map(score, vals)) == max(map(score, range(lo, hi+1, step)))
    splits = 0
    for q in range(2, 6):
        for a in range((q + 1) // 2, q):
            b = q - a
            for x in range(a * b + 1):
                expected = direct(a, b, x)
                assert best_for_lower(a, b, x)[0] == expected, (q, a, x)
                splits += 1
    print(f"Literal u,l4 and eight high-endpoint checks: {splits} lower splits")
    rng = Random(20261201)
    for _ in range(16):
        q = rng.randrange(6, 15)
        a = rng.randrange((q + 1) // 2, q)
        b = q - a
        x = rng.randrange(a * b + 1)
        score, witness = dense_quadratic_check(a, b, x)
        assert best_for_lower(a, b, x)[0] == score == partition_size(q, witness)
    print("Independent dense scans in u passed for 16 larger lower splits.")


if __name__ == "__main__":
    main()
