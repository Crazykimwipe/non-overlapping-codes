"""Certify the exact threshold for lengths 9 through 199, using Python 3.10+."""

from fractions import Fraction as F


def lower_example(n):
    return (n - 1) * (n // 2 - 1) - 1


def first_split_fraction(n, h):
    """Upper bound on b/q in at least one orientation of a maximum partition.

    h bounds the distance between c=(n-1)/n and the nearest normalized
    integer split. The same bound holds for all q sharing this upper bound.
    """
    if not h:
        return F(0)
    c = F(n - 1, n)
    y = (n - 2) * h / c
    if y >= F(1, 2):
        return F(1)
    # Delta/P from rounded split. P=c^(n-2) and (1+u)^m <= 1/(1-mu).
    D = n * h * h / (2 * (1 - y))
    z = F(n - 2, (n - 1) ** 2)
    W = c / n - D * (1 + 8 / z)
    if W <= 0:
        return F(1)
    s = 2 * h
    K = n * (1 - 2*y)
    if K*s*s/2 <= D:
        return F(1)
    return F(1, n) + D/W + W/(2*K)


def blackburn(n, q):
    """The real optimum split has left part q(n-1)/n, between these integers."""
    left = q * (n - 1) // n
    return max((q - i) * i ** (n - 1) for i in (left, min(q - 1, left + 1)))


def check_lower_example(n):
    q = lower_example(n)
    b = n // 2 - 1
    a = q - b
    # Move one length-two word to the left and put all higher levels on the right.
    previous, current = b, a*b - 1
    for level in range(3, n + 1):
        previous, current = current, a*current + previous
    if current <= blackburn(n, q):
        raise AssertionError(("lower witness", n, q))


def check_quadratic(n, q, a, b):
    """Certify each survivor by the two-letter bound of the threshold proof."""
    d = (n - 2)*b - a
    if not (a >= (n - 3)*b and d > 0 and n*b > 2*d):
        raise AssertionError(("unsupported split", n, q, a, b))
    denominator = 2*(n - 3)*(n*b - 2*d)
    margin = blackburn(n, q) - b*a**(n - 1)
    if denominator * margin < d*d * a**(n - 1):
        raise AssertionError(("uncertified quadratic", n, q, a, b))


def main():
    survivors = []
    tested = 0
    for n in range(9, 200):
        check_lower_example(n)
        first = lower_example(n) + 1
        cutoff = lower_example(n) + 3*n
        if first_split_fraction(n, F(1, 2*cutoff)) > F(1, n - 1):
            raise AssertionError(("uncertified tail", n, cutoff))
        for q in range(first, cutoff):
            tested += 1
            distance = min(q % n, n - q % n)
            bound = first_split_fraction(n, F(distance, n*q))
            for b in range(q//(n-1) + 1, int(q*bound) + 1):
                if (n - 1)*b < (n - 2)*q:
                    a = q - b
                    check_quadratic(n, q, a, b)
                    survivors.append((n, q, a, b))
    print("191 lower witnesses and 191 infinite upper tails certified.")
    print(f"{tested} intermediate (n, q) pairs. {len(survivors)} surviving first splits.")
    for s in survivors:
        print(s)


if __name__ == "__main__":
    main()
