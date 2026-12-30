"""I check every compatible quartet in the finite model of Theorem 1.3.
The reduction from complex subspaces is a separate argument in the paper.
"""
from collections import Counter, deque
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Assertions required")

# Each projective point has just one representative with first nonzero entry 1.
points = [v for v in product(range(3), repeat=4) if next((a for a in v if a), 0) == 1]


def compatible(v, w):
    return (v[0]*w[2] + v[1]*w[3] - v[2]*w[0] - v[3]*w[1]) % 3 != 0
V = set(range(len(points)))
N = [{j for j in V if compatible(v, points[j])} for v in points]
assert len(V) == 40 and all(len(A) == 27 for A in N)
counts = Counter()
pairs = Counter()
for base in combinations(range(40), 4):
    if any(u not in N[v] for u, v in combinations(base, 2)):
        continue
    choices = set.intersection(*(N[u] for u in base))
    full = set.union(*(N[u] for u in base)) == V  # no common symplectic perpendicular
    counts[full, len(choices)] += 1
    if not full:
        continue
    assert len(choices) == 8
    # In the link of the quartet, each vertex must itself have a cyclic link.
    links = {u: N[u] & choices for u in choices}
    assert Counter(map(len, links.values())) == {4: 4, 5: 4}
    for u, link in links.items():
        assert all(len(link & N[w]) == 2 for w in link)
        visited = {min(link)}
        for _ in range(len(link)):
            visited |= set.union(*(N[v] for v in visited)) & link
        assert visited == link
    edges = [e for e in combinations(choices, 2) if e[1] in N[e[0]]]
    triangles = [frozenset(t) for t in combinations(choices, 3)
                 if all(v in N[u] for u, v in combinations(t, 2))]
    assert (len(edges), len(triangles)) == (18, 12)
    assert all(len(set.intersection(*(links[u] for u in T))) == 0 for T in triangles)
    # A single exchange keeps two of the three added points.
    G = {T: [S for S in triangles if len(T & S) == 2] for T in triangles}
    hist = Counter()
    for i, T in enumerate(triangles):
        assert len(G[T]) == 3 and len(set.union(set(), *G[T]) - T) == 3
        q, dist = deque([T]), {T: 0}
        while q:
            S = q.popleft()
            for R in G[S]:
                if R not in dist:
                    dist[R] = dist[S] + 1
                    q.append(R)
        assert len(dist) == 12
        for R in triangles[i+1:]:
            assert dist[R] == 3 - len(T & R)
            hist[dist[R]] += 1
    assert hist == {1: 18, 2: 28, 3: 20}
    pairs.update(hist)
    if counts[True, 8] == 1:
        # A fixed ordering makes the example independent of the order of sets.
        vertex = dict(zip(sorted(choices), "ABCDEFGH"))
        labels = lambda T: "".join(sorted(vertex[v] for v in T))
        print("First full-rank quartet:", *(points[v] for v in base))
        for v, label in vertex.items():
            print(label, points[v])
        print("Completions:", *sorted(map(labels, triangles)))
        print()


assert counts == {(True, 8): 6480, (False, 6): 2880, (False, 0): 90}
assert pairs == {1: 116640, 2: 181440, 3: 129600}
print("Compatible quartets:", sum(counts.values()))
print("Quartets by full rank and number of extensions", sorted(counts.items()))
print("all 6480 full-rank links have 8 vertices, 18 edges, 12 triangles")
print("unordered distances per link", sorted(hist.items()))
print("unordered distances across all full-rank links", sorted(pairs.items()))
