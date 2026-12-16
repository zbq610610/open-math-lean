#!/usr/bin/env python3
"""Degree sequences of sphere triangulations with min degree >= 5 (Euler only), and sp_2."""
import math


def partitions_excess(e, mind=7, maxk=None):
    """multisets of degrees >= mind with sum (d-6) = e, as non-increasing lists"""
    if e == 0:
        yield []
        return
    for d in range(min(6 + e, 10**9), mind - 1, -1):
        for rest in partitions_excess(e - (d - 6), 7, None):
            if not rest or rest[0] <= d:
                yield [d] + rest


def sequences(n):
    out = []
    for e in range(0, n - 12 + 1):
        n5 = 12 + e
        for big in partitions_excess(e):
            n6 = n - n5 - len(big)
            if n6 < 0:
                continue
            cnt = {5: n5}
            if n6:
                cnt[6] = n6
            for d in big:
                cnt[d] = cnt.get(d, 0) + 1
            if max(cnt) > n - 1:
                continue
            out.append(dict(sorted(cnt.items())))
    return out


def sp2(cnt):
    ds = list(cnt)
    return max(sum(cnt.get(d + i, 0) for i in range(3)) for d in range(min(ds), max(ds) + 1))


def T(n):
    return -((-(2 * n + 12)) // 3)


def fmt(cnt):
    return " ".join(f"{d}:{c}" for d, c in cnt.items())


def pretty(cnt):
    return " ".join(f"{d}^{c}" for d, c in cnt.items())


if __name__ == "__main__":
    import sys
    for n in map(int, sys.argv[1:]):
        print(n, T(n), [pretty(c) for c in sequences(n) if sp2(c) <= T(n)])
