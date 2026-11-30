"""Check the two classifications below the proved alphabet thresholds.

At each lower split (a, x, u), use the exact maxima over levels four
and above derived in the paper. Verify the tabulated witnesses directly
from the nested-partition recurrence.
"""

# Entries are (split-construction size, maximum size, left-part sizes).
TABLES = {
    7: {
        2: (1, 5, (1, 0, 1, 0, 2, 0)),
        3: (64, 99, (2, 1, 0, 0, 0, 0)),
        4: (729, 829, (3, 1, 0, 0, 0, 0)),
        5: (4_096, 4_181, (4, 1, 0, 0, 0, 0)),
        10: (531_441, 536_750, (8, 3, 0, 0, 0, 0)),
        11: (1_062_882, 1_068_028, (9, 2, 0, 0, 0, 0)),
    },
    8: {
        2: (1, 8, (1, 0, 1, 1, 0, 3, 0)),
        3: (128, 247, (2, 1, 1, 0, 0, 0, 0)),
        4: (2_187, 2_753, (3, 2, 0, 0, 0, 0, 0)),
        5: (16_384, 17_711, (4, 1, 0, 0, 0, 0, 0)),
        6: (78_125, 79_244, (5, 1, 0, 0, 0, 0, 0)),
        12: (20_000_000, 20_315_879, (10, 3, 0, 0, 0, 0, 0)),
        13: (38_974_342, 39_104_984, (11, 2, 0, 0, 0, 0, 0)),
        20: (1_231_016_019, 1_232_802_264, (17, 3, 0, 0, 0, 0, 0)),
    },
}


def witness_size(q, left_sizes):
    """Realize the specified splits, checking feasibility at every level."""
    left = [0, left_sizes[0]]
    right = [0, q - left[1]]
    assert left[1] > 0 and right[1] > 0
    for level, size in enumerate((*left_sizes[1:], 0), start=2):
        width = sum(left[i] * right[level - i] for i in range(1, level))
        assert 0 <= size <= width
        left.append(size)
        right.append(width - size)
    return right[-1]


def scan(length, q):
    best = triples = 0
    for a in range((q + 1) // 2, q):
        b = q - a
        for x in range(a * b + 1):
            y = a * b - x
            z = a * y + b * x
            t = max(a * a + x, a * b + y)
            for u in range(z + 1):
                v = z - u
                width = a * v + b * u + x * y
                high = max(a * (t + x) + u, b * t + a * y + v)
                if length == 7:
                    score = high * width + (t * x + a * u) * v + t * y * u
                else:
                    right = a * high + t * x + a * u
                    left = b * high + t * y + a * v
                    d = width + left - right
                    h = min(width, max(0, d // 2))
                    fixed = t * u * v + high * (x * v + y * u)
                    score = right * width + fixed + h * (d - h)
                best = max(best, score)
                triples += 1
    return best, triples


def main():
    for length, expected_triples in ((7, 35_630), (8, 1_949_641)):
        threshold = (length - 1) * (length // 2 - 1)
        triples = 0
        exceptions = {}
        for q in range(2, threshold):
            baseline = max(j ** (length - 1) * (q - j) for j in range(1, q))
            size, count = scan(length, q)
            triples += count
            assert size >= baseline, (length, q)
            if size > baseline:
                exceptions[q] = baseline, size
        table = TABLES[length]
        assert exceptions == {q: row[:2] for q, row in table.items()}
        assert triples == expected_triples
        for q, (_, size, witness) in table.items():
            assert len(witness) == length - 1
            assert witness_size(q, witness) == size
        print(f"n={length}: {triples:,} triples, exceptional q={list(exceptions)}")


if __name__ == "__main__":
    main()
