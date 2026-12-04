"""Normalized nerve of the two-object category in 157-3/331–337.

A morphism m -> n is an n-tuple of signed coordinate terms on m variables.
All linear algebra is over F_2.  The largest degree is streamed.
"""

from itertools import product


def morphisms(source, target):
    terms = list(product(range(source), range(2)))
    for coordinates in product(terms, repeat=target):
        yield (source, target, coordinates)


def identity(dimension):
    return (dimension, dimension, tuple((i, 0) for i in range(dimension)))


def compose(first, second):
    source, _, first_terms = first
    _, target, second_terms = second
    terms = tuple((first_terms[j][0], first_terms[j][1] ^ sign)
                  for j, sign in second_terms)
    return (source, target, terms)


def extensions(chains, arrows):
    for chain in chains:
        for arrow in arrows[chain[-1][1]]:
            yield chain + (arrow,)


def normalized_faces(chain, identities):
    yield chain[1:]
    yield chain[:-1]
    for i in range(len(chain) - 1):
        middle = compose(chain[i], chain[i + 1])
        if middle not in identities:
            yield chain[:i] + (middle,) + chain[i + 2:]


def boundary_rank(chains, previous, identities):
    indices = {simplex: i for i, simplex in enumerate(previous)}
    pivots = {}
    count = 0
    for chain in chains:
        column = 0
        count += 1
        for face in normalized_faces(chain, identities):
            column ^= 1 << indices[face]
        while column:
            leading = column.bit_length() - 1
            if leading not in pivots:
                pivots[leading] = column
                break
            column ^= pivots[leading]
    return count, len(pivots)


def main():
    identities = {identity(1), identity(2)}
    outgoing = {
        m: [f for n in (1, 2) for f in morphisms(m, n) if f not in identities]
        for m in (1, 2)
    }
    one = [(f,) for family in outgoing.values() for f in family]
    two = list(extensions(one, outgoing))
    three = list(extensions(two, outgoing))
    four = extensions(three, outgoing)
    dimensions = [2, len(one)]
    ranks = [0, 1]  # the two vertices are connected
    for degree, (chains, previous) in enumerate(((two, one), (three, two),
                                                   (four, three)), 2):
        size, rank = boundary_rank(chains, previous, identities)
        dimensions.append(size)
        ranks.append(rank)
        print(f"degree {degree}: {size} chains, boundary rank {rank}")
    for degree in (1, 2, 3):
        print(f"dim H_{degree}: {dimensions[degree] - ranks[degree] - ranks[degree + 1]}")


if __name__ == "__main__":
    main()
