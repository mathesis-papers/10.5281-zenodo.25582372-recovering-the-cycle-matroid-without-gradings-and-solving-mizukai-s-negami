"""De Mier, Graphs and matroids determined by their Tutte polynomials
(2003), Figure A.2, p. 102. The vertex order is that of Section 4.
Run with Python 3.9 or later.
"""
from collections import Counter
from itertools import combinations

CORE = "01 02 03 04 06 12 13 15 16 23 24 45".split()


def components(edges):
    labels = list(range(7))
    for edge in edges:
        a, b = (labels[int(v)] for v in edge)
        labels = [a if x == b else x for x in labels]
    return len(set(labels))


def check(extra, projection, missing):
    edges = CORE + [extra]
    counts = Counter()
    triangles = []
    for size in range(14):
        for state in combinations(edges, size):
            k = components(state)
            counts[k, size, 13 - size] += 1
            if (k, size) == (5, 3):
                triangles.append(set(state))
    covered = set.union(*triangles)
    outputs = [frozenset(t | {e}) for t in triangles for e in edges if e not in t]
    assert len(triangles) == 7 and set(edges) - covered == missing
    assert len(outputs) == len(set(outputs)) == 70
    assert all(components(s) == 4 for s in outputs)
    assert sum(counts.values()) == 8192 and components(edges) == 1
    contracted = Counter(''.join(sorted(projection[int(v)] for v in edge)) for edge in CORE)
    print(extra, 'triangles', sorted(''.join(sorted(set(''.join(t)))) for t in triangles),
          'covered edges', len(covered), 'distinct products', len(outputs))
    return counts, contracted


g, cg = check("46", "3024151", {"15", "45"})
h, ch = check("35", "0123435", {"45"})
assert g == h and cg == ch
print('Common contracted multiset', *sorted(cg.elements()))
print('Equal Negami polynomials with', len(g), 'nonzero coefficients and', sum(g.values()), 'states each')


def drawing(labels, pairs):
    return {''.join(sorted(labels[int(i)] for i in edge)) for edge in pairs.split()}


# Number the dots in each drawing from zero, in reading order.
left = drawing('5641023', '02 03 12 13 14 24 34 25 36 45 46 56 35')
right = drawing('3210465', '01 02 03 13 23 14 25 34 35 12 46 06 26')
assert left == set(CORE + ['46']) and right == set(CORE + ['35'])
assert len(g) == 28 and g[1, 6, 7] == 545
print('Figure A.2 matches both edge lists. Each graph has', g[1, 6, 7], 'spanning trees.')
