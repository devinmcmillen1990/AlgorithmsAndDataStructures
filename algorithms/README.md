[Back to Algorithms and Data Structures](../README.md)

# Algorithms

Choose a topic by the operation you need to repeat. Each guide links to the problems, one Python solution per problem, and the commands to run the examples from the repository root.

## Ordering and lookup

| Topic | When it helps |
| --- | --- |
| [Sorting](./sorting/README.md) | Compare seven ways to reorder the same data, including ties, sparse keys and nearly sorted input. |
| [Searching](./searching/README.md) | Find the first occurrence using six different ways to narrow the search. |
| [String Matching](./string_matching/README.md) | Find overlapping patterns, search a trie of keywords or restore missing word boundaries. |

## Trees and graphs

| Topic | When it helps |
| --- | --- |
| [Union-Find](./union_find/README.md) | Merge groups as edges arrive or connect all sites at minimum cost. |
| [Binary Lifting](./binary_lifting/README.md) | Jump through a fixed successor rule or find a shared ancestor. |
| [Segment Trees](./segment_trees/README.md) | Update individual values and query whole intervals, including ordered transformations. |
| [Centroid Decomposition](./centroid_decomposition/README.md) | Maintain distances to changing sets of vertices in a fixed tree. |
| [Network Flow](./network_flow/README.md) | Route capacity, match workers to shifts or optimize projects with prerequisites. |

## Mathematics and optimization

| Topic | When it helps |
| --- | --- |
| [Matrix Exponentiation](./matrix_exponentiation/README.md) | Apply a linear transition many times by repeated squaring. |
| [Markov Chains](./markov_chains/README.md) | Predict a distribution, calculate a probability of success or find an expected waiting time. |
| [Bitmask Dynamic Programming](./bitmask_dynamic_programming/README.md) | Compress the history of a small set of decisions into a subset. |
| [Computational Geometry](./computational_geometry/README.md) | Construct a convex hull or find the nearest and farthest points. |
| [Fast Fourier Transform](./fast_fourier_transform/README.md) | Combine many coefficient pairs or score every alignment of two sequences. |
| [Linear Programming](./linear_programming/README.md) | Allocate divisible resources under competing linear constraints. |

## Walkthroughs and tests

Open the [step-by-step examples](./explorer.html) or the [matrix explorer](./matrix_exponentiation/explorer.html) in a browser from your local copy. Both work offline.

Each topic has a standalone `tests.py`. For example, run the two comparison suites from the repository root.

```shell
python algorithms/sorting/tests.py
python algorithms/searching/tests.py
```

Run `python -m unittest` for the whole repository. With pytest installed, `python -m pytest algorithms` runs just this section.
