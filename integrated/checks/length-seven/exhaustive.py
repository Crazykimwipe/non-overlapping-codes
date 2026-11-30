def maximum(q):
    best, pairs = 0, 0
    for a in range((q + 1) // 2, q):
        b = q - a
        for x in range(a*b + 1):
            pairs += 1
            y = a*b - x
            z = a*y + b*x
            K, d = a*z + x*y, b - a
            T = max(a*a + x, a*b + y)
            for P, s in ((a*(T + x), 1), (b*T + a*y + z, -1)):
                A = a - s*d
                f0 = P*K + T*x*z
                f1 = (P + s)*(K + d) + (T*x + a)*(z - 1) + T*y
                u = min(z, max(0, (f1 - f0 + 2*A) // (2*A)))
                f = (P + s*u)*(K + d*u) + (T*x + a*u)*(z - u) + T*u*y
                best = max(best, f)
    return best, pairs

exceptions, total = {}, 0
for q in range(2, 168):
    best, pairs = maximum(q)
    total += pairs
    baseline = max(a**6 * (q-a) for a in range(1, q))
    assert best >= baseline
    if best > baseline:
        exceptions[q] = best
assert total == 16_501_562
assert exceptions == {2: 5, 3: 99, 4: 829, 5: 4181,
                      10: 536750, 11: 1068028}
print(total, exceptions)
