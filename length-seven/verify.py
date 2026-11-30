"""Verify the length-seven classification using exact integer arithmetic."""

from fractions import Fraction


LENGTH = 7
FIRST_MODERATE_BOUND = 2 * LENGTH
UNIVERSAL_THRESHOLD = 4 * LENGTH * (LENGTH - 1)
MODERATE_BOUND = Fraction(6**6, 7**7) - Fraction(1, 96 * 7 * 6**2)

EXPECTED_EXCEPTIONS = {
    2: 5,
    3: 99,
    4: 829,
    5: 4181,
    10: 536750,
    11: 1068028,
}


def blackburn(q):
    return max(a**6 * (q - a) for a in range(1, q))


def nearest_vertex(curvature, linear, upper):
    """Maximize -curvature * u**2 + linear * u on the integers in [0, upper]."""
    nearest = (linear + curvature) // (2 * curvature)
    return min(upper, max(0, nearest))


def partition_size(q, left_sizes):
    """Check a witness and compute its size by the original recurrence."""
    left = [0, left_sizes[0]]
    right = [0, q - left_sizes[0]]
    for i, left_size in enumerate((*left_sizes[1:], 0), start=2):
        total = sum(left[j] * right[i - j] for j in range(1, i))
        if not 0 <= left_size <= total:
            raise ValueError(f"Infeasible level {i} for q={q}: {left_sizes}")
        left.append(left_size)
        right.append(total - left_size)
    return right[-1]


def best_moderate(q):
    """Return the best size and left cardinalities among moderate partitions."""
    best = -1
    witness = None
    for a in range((q + 1) // 2, (5 * q + 5) // 6):
        b = q - a
        for x in range(a * b + 1):
            y = a * b - x
            z = a * y + b * x
            d = b - a
            k = a * z + x * y

            right_weight = a * a + x
            left_weight = a * b + y
            level_five_left = left_weight > right_weight
            t = max(left_weight, right_weight)

            # The part common to the two quadratics is
            # (t*x + a*u)*(z-u) + t*u*y.
            common_linear = a * z + t * (y - x)
            common_constant = t * x * z
            for level_four_left in (False, True):
                if level_four_left:
                    multiplier = b * t + a * y + z
                    curvature = b
                    linear = multiplier * d - k + common_linear
                else:
                    multiplier = a * (t + x)
                    curvature = 2 * a - b
                    linear = multiplier * d + k + common_linear
                u = nearest_vertex(curvature, linear, z)
                score = multiplier * k + common_constant + u * (linear - curvature * u)
                if score > best:
                    w4 = k + d * u
                    l4 = w4 if level_four_left else 0
                    w5 = a * (w4 - l4) + x * (z - u) + u * y + b * l4
                    l5 = w5 if level_five_left else 0
                    best = score
                    witness = (a, x, u, l4, l5, 0)

    if witness is None or partition_size(q, witness) != best:
        raise RuntimeError(f"Invalid maximizing partition for q={q}")
    return best, witness


def main():
    exceptions = {}
    exact_checks = []
    print("q  B_7(q)   S_7(q)   exceptional witness (l_1,...,l_6)")
    for q in range(2, UNIVERSAL_THRESHOLD):
        baseline = blackburn(q)
        if q >= FIRST_MODERATE_BOUND and baseline > MODERATE_BOUND * q**LENGTH:
            continue

        exact_checks.append(q)
        moderate_size, witness = best_moderate(q)
        maximum = max(baseline, moderate_size)
        if maximum > baseline:
            exceptions[q] = maximum
        if q < FIRST_MODERATE_BOUND or maximum > baseline:
            display_witness = str(witness) if maximum > baseline else ""
            print(f"{q:2} {baseline:8} {maximum:8}   {display_witness}")

    if exceptions != EXPECTED_EXCEPTIONS:
        raise RuntimeError(f"Unexpected exception table: {exceptions}")
    print(f"Exact search for {len(exact_checks)} alphabet sizes, largest q={max(exact_checks)}.")
    print(f"Verified every 2 <= q < {UNIVERSAL_THRESHOLD}.")
    print(f"Together with Wu and Peng's Theorem 1, q_0(7) = {max(exceptions) + 1}.")


if __name__ == "__main__":
    main()
