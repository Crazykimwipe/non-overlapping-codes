"""Exact counts for the uniform-alphabet marker construction (Python 3.10+)."""

import argparse
import sys
from collections import deque
from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class Parameters:
    q: int
    a: int
    d: int
    k: int
    m: int
    t: int

    def __post_init__(self):
        if not (0 < self.a < self.q and 0 < self.d <= self.q - self.a):
            raise ValueError("expected nonempty A and D, with D contained in B")
        if not (0 < self.k < self.m and self.t > 0):
            raise ValueError("expected 1 <= k < m and at least one marker")


def choose_parameters(q, n):
    """Choose parameters exactly. The theorem guarantees pool capacity for n >= 4096."""
    if q < 2 or n < 128:
        raise ValueError("the uniform parameters require q >= 2 and n >= 128")

    a = (16 * q + n - 1) // n
    k, power_q, power_a = 0, 1, 1
    while 16 * power_q * q <= n * power_a * a:
        k += 1
        power_q *= q
        power_a *= a
    numerator = 4 * q * power_q
    denominator = n * power_a
    d = (numerator + denominator - 1) // denominator

    power, log_ceiling = 1, 0
    while power < n:
        power *= q
        log_ceiling += 1
    m = k + 2 + 2 * log_ceiling
    return Parameters(q, a, d, k, m, q**m // n)


def completion_counts(p):
    """Count length-r continuations by trailing-A state, ending in state zero."""
    rows = [(1,) + (0,) * p.k]
    for _ in range(p.m - p.k - 1):
        previous = rows[-1]
        rows.append(tuple(
            p.a * previous[min(state + 1, p.k)]
            + (p.q - p.a - (p.d if state == p.k else 0)) * previous[0]
            for state in range(p.k + 1)
        ))
    return rows


def branches(p, state):
    """Yield each legal half-open interval of next letters and its next state."""
    yield 0, p.a, min(state + 1, p.k)
    if state < p.k:
        yield p.a, p.a + p.d, 0
    if p.a + p.d < p.q:
        yield p.a + p.d, p.q, 0


def marker_statistics(p):
    """Return pool size, last selected marker, and terminal counts by length."""
    completions = completion_counts(p)
    words_per_guard = completions[-1][0]
    pool_size = p.a**p.k * p.d * words_per_guard
    if p.t > pool_size:
        raise ValueError(f"requested {p.t} markers from a pool of {pool_size}")

    guard_rank, rank = divmod(p.t - 1, words_per_guard)
    a_rank, d_rank = divmod(guard_rank, p.d)
    guard = [0] * p.k + [p.a + d_rank]
    for index in range(p.k - 1, -1, -1):
        a_rank, guard[index] = divmod(a_rank, p.a)

    boundary = []
    state_path = [0]
    for remaining in range(len(completions) - 2, -1, -1):
        state = state_path[-1]
        for first, stop, next_state in branches(p, state):
            per_letter = completions[remaining][next_state]
            block = (stop - first) * per_letter
            if rank < block:
                offset, rank = divmod(rank, per_letter)
                boundary.append(first + offset)
                state_path.append(next_state)
                break
            rank -= block

    terminal = {1: p.a}
    for depth in range(len(boundary)):
        # Earlier guards contribute their whole prefix trees. Every legal prefix
        # ending in B extends to a pool word by appending a string of B letters.
        count = guard_rank * completions[depth][0]
        for index, letter in enumerate(boundary[:depth]):
            for first, stop, next_state in branches(p, state_path[index]):
                smaller = max(0, min(stop, letter) - first)
                count += smaller * completions[depth - index - 1][next_state]
        if state_path[depth] == 0:
            count += 1
        terminal[p.k + 1 + depth] = count
    return pool_size, tuple(guard + boundary), terminal


def code_size(p, n, terminal=None):
    """Count length-n codewords without constructing the marker set or the code."""
    if n <= p.m:
        raise ValueError("word length must exceed marker length")
    if terminal is None:
        _, _, terminal = marker_statistics(p)

    avoid = deque([1], maxlen=p.m)
    tail_length = n - p.m
    for length in range(1, tail_length + 1):
        total = p.q * avoid[-1]
        if length >= p.m:
            total -= p.t * avoid[0]
        avoid.append(total)
    admissible = avoid[-1] - sum(
        count * avoid[-length - 1]
        for length, count in terminal.items()
        if length <= tail_length
    )
    return p.t * admissible


def self_test():
    """Compare with literal word enumeration on several small custom parameters."""
    for q, a, d, k, m in ((2, 1, 1, 1, 3), (3, 1, 1, 1, 5), (4, 2, 1, 2, 5),
                          (4, 1, 2, 1, 4), (4, 2, 2, 2, 5), (3, 1, 2, 2, 3)):
        def guard(word):
            return all(letter < a for letter in word[:k]) and a <= word[k] < a + d

        pool = [
            word for word in product(range(q), repeat=m)
            if guard(word) and word[-1] >= a
            and not any(guard(word[i:i + k + 1]) for i in range(1, m - k))
        ]
        for t in sorted({1, (len(pool) + 1) // 2, len(pool)}):
            p = Parameters(q, a, d, k, m, t)
            markers = set(pool[:t])
            prefixes = {word[:j] for word in markers for j in range(1, m)}
            pool_size, last, terminal = marker_statistics(p)
            expected_terminal = {1: a}
            expected_terminal.update({
                j: sum(len(word) == j and word[-1] >= a for word in prefixes)
                for j in range(k + 1, m)
            })
            if (pool_size, last, terminal) != (len(pool), pool[t - 1], expected_terminal):
                raise RuntimeError(f"marker statistics disagree with enumeration for {p}")
            for length in (1, m - 1, m, m + 1):
                tails = [
                    word for word in product(range(q), repeat=length)
                    if word[-1] >= a
                    and all(word[i:] not in prefixes for i in range(length))
                    and all(word[i:i + m] not in markers for i in range(length - m + 1))
                ]
                if code_size(p, m + length, terminal) != t * len(tails):
                    raise RuntimeError(f"code size disagrees with enumeration for {p}")
                code = {marker + tail for marker in markers for tail in tails}
                for j in range(1, m + length):
                    if {word[:j] for word in code} & {word[-j:] for word in code}:
                        raise RuntimeError(f"enumerated code has an overlap for {p}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("q", nargs="?", type=int, help="alphabet size, at least 2")
    parser.add_argument("n", nargs="?", type=int,
                        help="word length (n >= 4096 is guaranteed; smaller n >= 128 are checked)")
    parser.add_argument("--exact", action="store_true", help="print the full integer code size")
    parser.add_argument("--self-test", action="store_true", help="check the counts by enumeration")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        print("Small-pool and code-size checks passed.")
    if args.q is None and args.n is None and args.self_test:
        return
    if args.q is None or args.n is None:
        parser.error("provide both q and n")

    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    try:
        p = choose_parameters(args.q, args.n)
        pool_size, _, terminal = marker_statistics(p)
        size = code_size(p, args.n, terminal)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"q={p.q}, n={args.n}, a={p.a}, d={p.d}, k={p.k}, m={p.m}")
    print(f"marker pool={pool_size}, selected markers={p.t}")
    print(f"n |C| / q^n = {args.n * size / p.q**args.n:.10f}")
    if args.exact:
        print(f"|C| = {size}")


if __name__ == "__main__":
    main()
