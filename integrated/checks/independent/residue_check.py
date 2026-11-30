"""Independent checks of the full threshold bridge, using integer inequalities."""


def baseline(n, q):
    # The two integers neighboring the continuous maximum give every maximum.
    s = q * (n - 1) // n
    return max(a ** (n - 1) * (q - a) for a in (s, s + 1))


def finite_max(n, q):
    # All later levels can be fixed at endpoints when twice their degree exceeds n.
    def extend(left, right):
        i = len(left)
        w = sum(left[j] * right[i-j] for j in range(1, i))
        if i == n:
            return w
        choices = range(w + 1) if 2 * i <= n else (0, w) if w else (0,)
        return max(extend(left + [x], right + [w-x]) for x in choices)
    return max(extend([0, a], [0, q-a]) for a in range((q + 1) // 2, q))


def integer_bridge(n):
    # Write the peak as H/T, the baseline as B/q^n and the gap as D/(T q^n).
    H, T = (n - 1) ** (n - 1), n ** n
    threshold = (n - 1) * (n // 2 - 1)
    tests = 0
    survivors, unbounded, failed = [], [], []
    ends = set()
    q = threshold
    # Cycle by alphabet, rather than advancing a single residue at a time.
    while len(ends) < n:
        residue = q % n
        if residue not in ends:
            tests += 1
            s = q * (n - 1) // n
            B = baseline(n, q)
            Q = q ** n
            D = H * Q - B * T
            E = B * T * (n - 2) - 8 * D * (n - 1) ** 2
            if D == 0:
                assert residue == 0
                ends.add(residue)
            elif E <= 0:
                unbounded.append(q)
            else:
                # E represents the endpoint lower numerator over T Q (n-2).
                K = T * 2 * n * s ** (n - 2)
                if n * (n - 1) * (D * (n-2) * K + H * q ** (n-2) * E) <= E * K:
                    ends.add(residue)
                else:
                    L = K * q * q * (n - 2)
                    bmax = q * ((L // n) * E + D * (n-2) * L + E * E) // (E * L)
                    for b in range(q // (n-1) + 1, bmax + 1):
                        a, d = q-b, (n-1)*b - q
                        survivors.append((n,q,a,b,d))
                        if not (0 < d <= b and 2*(n-3)*(n*b-2*d)*(B-b*a**(n-1)) >= a**(n-1)*d*d):
                            failed.append(q)
        q += 1
    return tests, survivors, unbounded, failed


def main():
    full_tests = 0
    all_candidates = []
    direct = []
    for n in range(5, 200):
        b = n // 2 - 1
        q = (n - 1) * b - 1
        a = q - b
        prev, curr = b, a*b - 1
        for _ in range(3, n + 1):
            prev, curr = curr, a*curr + prev
        assert curr > baseline(n,q)
        tests, candidates, unbounded, failed = integer_bridge(n)
        full_tests += tests
        all_candidates.extend(candidates)
        for q in sorted(set(unbounded + failed)):
            assert n <= 7
            val = finite_max(n, q)
            assert val == baseline(n,q), (n,q,val)
            direct.append((n,q,val))
    print('tests',full_tests,'tails',sum(range(5,200)))
    print('integer candidates',all_candidates)
    print('independent fallback maxima',direct)


if __name__ == '__main__':
    main()
