"""Exact finite checks of the identities used in the alphabet threshold proof.

The mathematical lower and upper bounds are proved in threshold.tex. These
checks exercise their combinatorial formulas with Python integers.
"""

from random import Random


def last_example(n):
    b = n // 2 - 1
    q = (n - 1) * b - 1
    return q - b, b


def marked_size(n, a, b, x):
    previous, current = b, a * b - x
    for _ in range(3, n + 1):
        previous, current = current, a * current + x * previous
    return current


def best_blackburn(n, a, b):
    q = a + b
    # The real maximizer is q(n-1)/n and the objective is unimodal.
    low = q * (n - 1) // n
    return max(i**(n - 1) * (q - i) for i in (low, min(q - 1, low + 1)))


def partition_value(q, left):
    right = [0, q - left[1]]
    for i in range(2, len(left) + 1):
        width = sum(left[j] * right[i - j] for j in range(1, i))
        if i == len(left):
            return width
        if not 0 <= left[i] <= width:
            raise ValueError("infeasible split")
        right.append(width - left[i])
    raise ValueError("partition too short")


def random_split(n, a, b, rng):
    left, right = [0, a], [0, b]
    for i in range(2, n):
        width = sum(left[j] * right[i - j] for j in range(1, i))
        choice = rng.choice((0, width, rng.randrange(width + 1)))
        left.append(choice)
        right.append(width - choice)
    return left


def check_support():
    rng = Random(20261201)
    tested = 0
    for n in range(4, 20):
        for b in range(1, 5):
            for a in range(b, n * b + 1):
                left = random_split(n, a, b, rng)
                first_zero = max(2, n - a // b)
                truncated = left[:first_zero] + [0] * (n - first_zero)
                before = partition_value(a + b, left)
                after = partition_value(a + b, truncated)
                if before > after:
                    raise AssertionError((n, a, b, left, truncated))
                tested += 1
    return tested


def check_neighbors():
    tested = 0
    for n in range(160, 361):
        for d in range(1, 6):
            for s in range(-4, 2 * d):
                if (n - s) % 2:
                    continue
                b = (n - s) // 2
                a = (n - 2) * b - d
                basic = b * a**(n - 1)
                gain = (b - 1) * (a + 1)**(n - 1) - basic
                den = 2 * (n - 3) * (n * b - 2 * d)
                if gain * den <= a**(n - 1) * d * d:
                    raise AssertionError(("adjacent split", n, b, d))
                for x in (0, 1, d * b, min(d * b**2, a * b)):
                    actual = marked_size(n, a, b, x) - basic
                    upper = (2 * a**(n - 3) * d * x
                             - a**(n - 5) * (n - 3) * (n * b - 2 * d) * x * x)
                    if 2 * actual > upper:
                        raise AssertionError(("quadratic coefficient", n, b, d, x))
                tested += 1
    return tested


def main():
    for n in range(5, 513):
        a, b = last_example(n)
        size = marked_size(n, a, b, 1)
        if not size > best_blackburn(n, a, b) == b * a**(n - 1):
            raise AssertionError(("last exceptional example", n, a, b))
    print("The lower witness exceeds the best alphabet split for n=5,...,512.")
    print(f"Integer support truncations checked: {check_support()}.")
    print(f"Adjacent splits and quadratic bounds checked: {check_neighbors()}.")


if __name__ == "__main__":
    main()
