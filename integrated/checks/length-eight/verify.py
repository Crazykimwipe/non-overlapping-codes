"""Exact maximum sizes of non-overlapping codes of length eight.

The calculation uses the integer partition theorem, Chee's skew bound and
Wu--Peng's moderate bound. Requires only the Python 3.10 standard library.
"""

from argparse import ArgumentParser
from fractions import Fraction


LENGTH = 8
THRESHOLD_BOUND = 4 * LENGTH * (LENGTH - 1)
MODERATE_BOUND = Fraction(7**7, 8**8) - Fraction(1, 96 * 8 * 7**2)
EXCEPTIONS = {
    2: 8,
    3: 247,
    4: 2753,
    5: 17711,
    6: 79244,
    12: 20315879,
    13: 39104984,
    20: 1232802264,
}


def baseline(q):
    return max(a**7 * (q - a) for a in range(1, q))


def partition_size(q, left):
    """Size a witness by the original convolution, checking each split."""
    right = [0, q - left[0]]
    if not 0 < left[0] < q or len(left) != 7:
        raise ValueError("invalid first split or witness length")
    left = [0, *left, 0]
    for level in range(2, 9):
        width = sum(left[j] * right[level - j] for j in range(1, level))
        if not 0 <= left[level] <= width:
            raise ValueError(f"infeasible cardinality at level {level}")
        right.append(width - left[level])
    return right[8]


def where_nonnegative(lo, hi, constant, slope):
    """Restrict [lo,hi] to the integers u satisfying constant+slope*u >= 0."""
    if slope > 0:
        lo = max(lo, -(constant // slope))
    elif slope < 0:
        hi = min(hi, constant // -slope)
    elif constant < 0:
        hi = lo - 1
    return lo, hi


def quadratic_candidates(quad, linear, lo, hi, step=1):
    """Maximizers of a quadratic on lo, lo+step, ... <= hi include a return value."""
    if lo > hi:
        return ()
    count = (hi - lo) // step
    if quad >= 0:
        return (lo, lo + step * count)
    # The continuous vertex in this progression has index
    # (linear+2*quad*lo)/(-2*quad*step). Round to the nearest integer.
    index = (linear + 2 * quad * lo - quad * step) // (-2 * quad * step)
    return (lo + step * min(count, max(0, index)),)


def best_for_lower(a, b, x):
    """Return the best (size,u,h,l5-is-all,l6-is-all) for fixed first two splits."""
    y = a * b - x
    z = a * y + b * x
    w0, w1 = a * z + x * y, b - a  # w4 = w0+w1*u
    t_right, t_left = a * a + x, a * b + y
    t = max(t_right, t_left)

    # A level-five endpoint contributes H*w5. On each of these two affine
    # branches H is the larger of the right and left coefficients.
    hr, hl = a * (t + x), b * t + a * y + z
    best = -1
    best_choice = None
    for h0, h1, left5 in ((hr, 1, False), (hl, -1, True)):
        margin = hl - hr if left5 else hr - hl
        lo, hi = where_nonnegative(0, z, margin, 2 * h1)
        if lo > hi:
            continue

        r0, r1 = a * h0 + t * x, a * h1 + a
        l0, l1 = b * h0 + t * y + a * z, b * h1 - a
        # When level four is entirely right or left the objective is
        # R*w4+F or L*w4+F respectively, with F=t*u*(z-u)+H*(x*z+(y-x)*u).
        f2 = -t + h1 * (y - x)
        f1 = t * z + h0 * (y - x) + h1 * x * z
        right_quad = r1 * w1 + f2
        right_linear = r0 * w1 + r1 * w0 + f1
        left_quad = l1 * w1 + f2
        left_linear = l0 * w1 + l1 * w0 + f1
        d0, d1 = w0 + l0 - r0, w1 + l1 - r1  # 2 * vertex in level four

        # For D<=0 the best l4 is zero. For D>=2*w4 it is all of w4.
        lower = where_nonnegative(lo, hi, -d0, -d1)
        upper = where_nonnegative(lo, hi, d0 - 2 * w0, d1 - 2 * w1)
        candidates = list(quadratic_candidates(right_quad, right_linear, *lower))
        candidates.extend(quadratic_candidates(left_quad, left_linear, *upper))

        # In the interior add floor(D^2/4) to the right-endpoint objective.
        # On either parity class of u the discarded remainder is constant.
        middle = where_nonnegative(lo, hi, d0, d1)
        middle_lo, middle_hi = where_nonnegative(*middle, 2 * w0 - d0, 2 * w1 - d1)
        middle_quad = 4 * right_quad + d1 * d1
        middle_linear = 4 * right_linear + 2 * d0 * d1
        for first in (middle_lo, middle_lo + 1):
            candidates.extend(quadratic_candidates(middle_quad, middle_linear,
                                                   first, middle_hi, 2))

        right_constant = r0 * w0 + h0 * x * z
        for u in candidates:
            width = w0 + w1 * u
            d = d0 + d1 * u
            h = max(0, min(width, d // 2))
            size = right_constant + u * (right_linear + right_quad * u) + h * (d - h)
            if size > best:
                best = size
                best_choice = (u, h, left5, t_left > t_right)
    return best, best_choice


def best_moderate(q):
    best = -1
    witness = None
    pairs = 0
    for a in range((q + 1) // 2, (6 * q + 6) // 7):
        b = q - a
        for x in range(a * b + 1):
            pairs += 1
            size, choice = best_for_lower(a, b, x)
            if size > best:
                u, h, left5, left6 = choice
                y = a * b - x
                v = a * y + b * x - u
                r4 = a * v + b * u + x * y - h
                w5 = a * r4 + b * h + x * v + y * u
                l5 = w5 if left5 else 0
                w6 = a * (w5 - l5) + b * l5 + x * r4 + y * h + u * v
                witness = (a, x, u, h, l5, w6 if left6 else 0, 0)
                best = size
    if partition_size(q, witness) != best:
        raise RuntimeError(f"witness mismatch for q={q}")
    return best, witness, pairs


def check(limit=THRESHOLD_BOUND - 1):
    exceptions = {}
    searched = []
    pairs = 0
    for q in range(2, min(limit + 1, THRESHOLD_BOUND)):
        basic = baseline(q)
        if q >= 2 * LENGTH and basic > MODERATE_BOUND * q**LENGTH:
            continue
        searched.append(q)
        moderate, witness, count = best_moderate(q)
        pairs += count
        if moderate > basic:
            exceptions[q] = moderate
            print(q, basic, moderate, witness, flush=True)
    print(f"Exact lower split pairs {pairs}; {len(searched)} alphabet sizes; "
          f"largest exact search q={max(searched)}.", flush=True)
    expected = {q: size for q, size in EXCEPTIONS.items() if q <= limit}
    if exceptions != expected:
        raise RuntimeError(f"Unexpected exception table: {exceptions}")
    if limit >= THRESHOLD_BOUND - 1:
        print("Together with Wu and Peng's Theorem 1, q_0(8) = 21.")
    return exceptions


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=THRESHOLD_BOUND - 1)
    args = parser.parse_args()
    if args.through < 2:
        parser.error("--through must be at least 2")
    check(args.through)
