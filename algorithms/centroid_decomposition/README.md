[Back to Algorithms](../README.md)

# Centroid Decomposition

A centroid is a vertex whose removal leaves no component larger than half of the original tree. Remove it, find a centroid in each remaining component and repeat. Each vertex belongs to at most O(log(n + 1)) such components. This structure is useful for repeated distance questions on an unweighted tree.

## Worked example

```text
original path      0 — 1 — 2 — 3 — 4 — 5 — 6
first centroid                 3
remaining paths    0 — 1 — 2       4 — 5 — 6
next centroids         1               5

vertex 0 records   (3, 3, 2), (1, 1, 0), (0, 0, -1)
                    center, distance, branch
```

For vertices 0 and 6 the path passes through 3, giving distance 3 + 3. For 0 and 2 both first records point into branch 2. Adding their distances to 3 would count a detour. At center 1 their branches differ, and the correct sum is 1 + 1. Each pair splits at exactly one level. The shared code builds all records in O(n log(n + 1)) time and space without deep recursion, even on a long chain. All problems use vertices 0 through n − 1.

[Step through an example](../explorer.html#centroid_decomposition) in a browser from a local copy. The [shared Python implementation](./centroid_decomposition.py) contains the reusable operations.

## Problems

| Problem | Key idea |
| --- | --- |
| [Nearest Active Beacon](./01_nearest_beacon/README.md) | Store the shortest known beacon distance at each centroid |
| [Pairs at Exact Distance](./02_pairs_at_distance/README.md) | At each centroid look up the complementary distance k − d among earlier vertices |
| [Delivery Depots](./03_delivery_depots/README.md) | Maintain counts and sums of distances at each centroid and within each branch |

## Running the code

From the repository root, run the [tests](./tests.py) for all three problems.

```shell
python algorithms/centroid_decomposition/tests.py
```

Run the story example to see two inputs in action.

```shell
python algorithms/centroid_decomposition/03_delivery_depots/delivery_depots.py
```
