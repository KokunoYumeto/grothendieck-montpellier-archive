#!/usr/bin/env python3
"""Enumerate double polars for the chain 0 < m < 1 and its deletion.

This is a finite failure control, not a check of the infinite hypotheses.
Only endpoint inequalities and the definitions of polar and trace are used.
"""

from itertools import combinations


def proper_pairs(points):
    return tuple((a, b) for a in points for b in points if a < b)


def orthogonal(left, right):
    a, b = left
    c, d = right
    return b <= c or d <= a


def polar(subset, space):
    return frozenset(q for q in space if all(orthogonal(q, r) for r in subset))


def closed_sets(space):
    result = []
    for size in range(len(space) + 1):
        for entries in combinations(space, size):
            subset = frozenset(entries)
            if polar(polar(subset, space), space) == subset:
                result.append(subset)
    return result


point_names = {0: "0", 1: "m", 2: "1"}


def show(subset):
    return "{" + ", ".join(
        f"[{point_names[a]},{point_names[b]}]" for a, b in sorted(subset)
    ) + "}"


def main():
    points = (0, 1, 2)
    q_space = proper_pairs(points)
    r_space = proper_pairs((0, 2))
    q_closed = closed_sets(q_space)
    r_closed = closed_sets(r_space)
    short_left = frozenset({(0, 1)})
    short_right = frozenset({(1, 2)})
    empty = frozenset()
    assert set(q_closed) == {empty, short_left, short_right, frozenset(q_space)}
    assert set(r_closed) == {empty, frozenset(r_space)}
    assert short_left != short_right
    assert short_left.intersection(r_space) == short_right.intersection(r_space)
    assert polar(short_left, q_space) == short_right
    assert polar(short_right, q_space) == short_left

    print("Definition control: V = {0 < m < 1}; W = {0 < 1}.")
    print("Q(V) =", show(q_space))
    print("Q(W), embedded by endpoints =", show(r_space))
    print("Orthogonal ordered pairs in Q(V):")
    for q in q_space:
        for r in q_space:
            if orthogonal(q, r):
                print(" ", show({q}), "perp", show({r}))
    print("Closed sets in Q(V), their polars, and traces:")
    for subset in q_closed:
        print(" ", show(subset), "polar", show(polar(subset, q_space)),
              "trace", show(subset.intersection(r_space)))
    print("Closed sets in Q(W) and their polars:")
    for subset in r_closed:
        print(" ", show(subset), "polar", show(polar(subset, r_space)))
    print("Both (0,m) and (m,1) are empty.")
    print("In V, inf(empty)=1 and sup(empty)=0, neither equal to m.")
    print("Distinct closed singletons {[0,m]} and {[m,1]} both have empty trace.")
    print("RESULT: trace is not injective. All enumerated assertions passed.")


if __name__ == "__main__":
    main()
