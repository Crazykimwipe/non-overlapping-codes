"""Independent inclusion–exclusion counts and literal overlap checks."""
from itertools import product
from math import comb
from decimal import Decimal, localcontext

def avoid(q, s, m, t):
    return sum((-t)**j * comb(s-(m-1)*j, j) * q**(s-m*j)
               for j in range(s//m+1))


def word(q, value, size):
    return tuple(value//q**i % q for i in reversed(range(size)))


def check_overlap(words):
    for j in range(1, len(words[0])):
        assert {w[:j] for w in words}.isdisjoint(w[-j:] for w in words)


def fixed(q, n):
    k = 0
    while q**(k+3) <= n:
        k += 1
    m = 2*k+1
    t = q**m//n
    family = [(0,)*k+(1,)+word(q,i,k-1)+(1,) for i in range(t)]
    check_overlap(family)
    prefixes = {w[:j] for w in family for j in range(1,m)}
    minimal = {p for p in prefixes if all(p[j:] not in prefixes for j in range(1,len(p)))}
    banned = sum(avoid(q,n-m-l,m,t)*sum(len(p)==l for p in minimal)
                 for l in {len(p) for p in minimal})
    return t*(avoid(q,n-m,m,t)-banned), t


def classical(n):
    best = 0
    for k in sorted(range(1,n-1), key=lambda k: abs(k-(n.bit_length()-1))):
        length = n-k-2
        if 1 << length <= best:
            continue
        blocks, remainder = divmod(length, k)
        if blocks and ((1 << k)-1)**blocks << remainder <= best:
            continue
        best = max(best, avoid(2,length+1,k+1,1)-avoid(2,length,k+1,1))
    return best


def main():
    with localcontext() as ctx:
        ctx.prec = 32
        for n, t, left, right in (
            (181,11,"0.17889989","0.18055463"),
            (724,45,"0.18272865","0.17627245"),
            (1448,90,"0.18334637","0.17540060"),
            (5792,362,"0.18379238","0.17464414"),
            (23170,1448,"0.18390312","0.17441955"),
        ):
            size, count = fixed(2,n)
            old = classical(n)
            assert count == t
            assert (f"{Decimal(n*size)/2**n:.8f}", f"{Decimal(n*old)/2**n:.8f}") == (left,right)
            print(n, count, left, right)
    assert fixed(2,16)[0] == 472
    for q in (2,3):
        for k in (1,2):
            pool = [w for w in product(range(q),repeat=k+4)
                    if w[:k+1] == (0,)*k+(1,) and w[-1] != 0
                    and all(w[i:i+k+1] != w[:k+1] for i in range(1,4))]
            check_overlap(pool)
    print("Independent table, worked example, and literal guard-pool overlaps passed.")


if __name__ == "__main__":
    main()
