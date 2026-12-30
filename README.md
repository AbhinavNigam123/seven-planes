# Seven planes in complex five-space

**[Abhinav Nigam](https://orcid.org/0009-0001-2329-6356)** · [Preprint](https://hexagonmath.org/2612.12356v1) · [PDF](https://hexagonmath.org/pdf/2612.12356v1) · [LaTeX source](https://hexagonmath.org/src/2612.12356v1) · [Python check](exchange.py)

Fix four planes. How many ways can you add three more, and how many planes do you have to replace to get from one completion to another?

In [Corollary 8.1](https://hexagonmath.org/pdf/2612.12356v1#page=13) of my paper, the eight choices for a fifth plane form the vertices of a triangulated sphere. Its **12 triangles** are the completions to seven. Moving across an edge replaces one plane. The shortest path between two added triples has length

$$
d(T,T') = 3 - |T \cap T'|.
$$

Here I check the finite part of that result by enumerating all compatible quartets.

## One example

The first full-rank quartet in [the output](exchange.txt) has eight extensions, labelled A through H. These are its twelve completions.

~~~text
ACD   ACH   ADF   AFH   BCD   BCE
BDG   BEG   CEH   DFG   EGH   FGH
~~~

To go from **ACD** to **FGH**, you need at least three exchanges because the triples have no plane in common. Here is a shortest path.

**ACD → ADF → DFG → FGH**

The four original planes stay fixed. Each step removes one plane and introduces one that belongs to the target.

## Reproduce the count

Run the following command with Python 3.10 or later. The script uses only the standard library.

~~~sh
python -I -B exchange.py
~~~

The script enumerates all 9,450 compatible quartets in the forty-point model. For each full-rank quartet, it checks the vertex links, counts the faces and computes all 66 distances by breadth-first search.

| Full-rank link | Count |
| --- | ---: |
| Vertices | 8 |
| Edges | 18 |
| Triangles | 12 |

| Exchanges | Unordered pairs per link | Across all 6,480 full-rank links |
| ---: | ---: | ---: |
| 1 | 18 | 116,640 |
| 2 | 28 | 181,440 |
| 3 | 20 | 129,600 |

The rank assumption matters. Within this finite model, 2,880 other quartets have six extensions each and 90 have none.

## From planes to forty points

In the paper I fix four complex two-planes in $\mathbb{C}^5$ with orthogonal projections satisfying $P_iP_jP_i=P_i/3$ for distinct indices. I also require

$$
D=\sum_{i<j}(W_i+W_j)^\perp=\mathbb{C}^5.
$$

[Theorem 1.3](https://hexagonmath.org/pdf/2612.12356v1#page=2) gives the reduction to a finite symplectic space. The script starts there. It represents each projective point by a vector in $\mathbb{F}_3^4$ whose first nonzero coordinate is one. Two points $(a,b)$ and $(c,d)$ are compatible when $a\cdot d-b\cdot c$ is nonzero modulo three. A quartet has full finite rank when no projective point is perpendicular to all four.

The enumeration checks the finite incidence and distance claims. The reduction from complex planes, the classification and the stability estimates have separate mathematical arguments in the paper.

## Research and verification

I directed this investigation and requested separate derivations and adversarial checks. I used OpenAI Codex extensively, with GPT-6.3 Astra selected for the manuscript work. AI systems contributed the construction, mathematical arguments, proof development, code, tests and writing. I make no claim of independent human verification or a complete formal proof.

## License

I release the code and accompanying documentation under the [MIT License](LICENSE), including the code in v1.0.0. The linked preprint retains its existing terms.
