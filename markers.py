"""Exact sizes for the marker construction. Python 3.10+, standard library."""

from collections import deque


def choose_parameters(q, n):
    """Use the all-length theorem's parameters, with integer arithmetic."""
    if q < 2 or n < q**4:
        raise ValueError("the default construction requires q >= 2 and n >= q**4")
    power, exponent = 1, 0
    while power <= n // q:
        power *= q
        exponent += 1
    k = exponent - 2
    return k, q ** (2 * k + 1) // n


def terminal_counts(q, k, t):
    """Counts of suffix-minimal proper marker prefixes, grouped by length."""
    if q < 2 or k < 1 or not 1 <= t <= q ** (k - 1):
        raise ValueError("expected q >= 2, k >= 1 and 1 <= t <= q**(k-1)")
    counts = {1: 1, k + 1: 1}  # the words 0 and 0^k 1
    for depth in range(1, k):
        completions = q ** (k - 1 - depth)
        prefixes = (t + completions - 1) // completions
        ending_in_zero = (prefixes + q - 1) // q
        counts[k + 1 + depth] = prefixes - ending_in_zero
    return counts


def code_size(q, n, k, t):
    """Count the code with the first t payloads of length k-1 in lexical order."""
    endings = terminal_counts(q, k, t)
    m = 2 * k + 1
    tail_length = n - m
    if tail_length < m - 1:
        raise ValueError("exact count here requires n >= 2*m-1")
    avoid = deque([1], maxlen=m)
    for length in range(1, tail_length + 1):
        total = q * avoid[-1]
        if length >= m:
            total -= t * avoid[0]
        avoid.append(total)
    admissible = avoid[-1] - sum(count * avoid[-length - 1]
                                 for length, count in endings.items())
    return t * admissible


def classical_size(q, n, k):
    """Gilbert--Levenshtein family: 0^k, nonzero, run-free body, nonzero."""
    if q < 2 or not 1 <= k <= n - 2:
        raise ValueError("expected q >= 2 and 1 <= k <= n-2")
    body = n - k - 2
    avoid = deque([1], maxlen=k + 1)
    for length in range(1, body + 1):
        total = q * avoid[-1]
        if length == k:
            total -= 1
        elif length > k:
            total -= (q - 1) * avoid[0]
        avoid.append(total)
    return (q - 1)**2 * avoid[-1]


def best_classical(q, n):
    """Optimize over every run length. A decreasing prefix bound ends the loop."""
    if q < 2 or n < 3:
        raise ValueError("expected q >= 2 and n >= 3")
    best_k, best_size = 1, 0
    upper = (q - 1)**2 * q ** (n - 3)
    for k in range(1, n - 1):
        if upper <= best_size:
            break
        size = classical_size(q, n, k)
        if size > best_size:
            best_k, best_size = k, size
        upper //= q
    return best_k, best_size


if __name__ == "__main__":
    import argparse
    import math

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("q", type=int, help="alphabet size")
    parser.add_argument("n", type=int, help="word length, at least q**4")
    parser.add_argument("--compare", action="store_true", help="also optimize the classical run length")
    args = parser.parse_args()
    try:
        k, t = choose_parameters(args.q, args.n)
        size = code_size(args.q, args.n, k, t)
    except ValueError as exc:
        parser.error(str(exc))
    scale = args.q**args.n
    print(f"q={args.q}, n={args.n}, k={k}, marker length={2*k+1}, markers={t}")
    print(f"n |C| / q^n      {args.n * size / scale:.10f}")
    if args.compare:
        best_k, best = best_classical(args.q, args.n)
        print(f"classical best   {args.n * best / scale:.10f} (k={best_k})")
        print(f"larger code      {'markers' if size > best else 'classical' if size < best else 'tie'}")
    print(f"limiting value   {(args.q - 1) / (args.q * math.e):.10f}")
