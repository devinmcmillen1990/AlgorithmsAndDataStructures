[Back to Algorithms](../README.md)

# Union-Find

When edges only arrive, two questions recur. Which vertices are connected, and did this edge join separate groups? Union-find represents each group by a root. Following parent pointers finds that representative. Joining smaller trees beneath larger ones keeps paths short.

## Worked example

```text
start      {0} {1} {2} {3}     4 groups
join 0,1   {0,1} {2} {3}       3 groups
join 2,3   {0,1} {2,3}         2 groups
join 1,2   {0,1,2,3}           1 group
join 0,3   {0,1,2,3}           already connected
```

The last edge can close a cycle without changing the component count. During a lookup, path halving makes each visited node point to its grandparent. Union by size plus compression gives amortized O(α(n)) per operation, where the inverse Ackermann function grows extremely slowly. Removing edges requires a different strategy.

[Step through an example](../explorer.html#union_find) in a browser from a local copy. The [shared Python implementation](./union_find.py) contains the reusable operations.

## Problems

| Problem | Key idea |
| --- | --- |
| [Components After Each Link](./01_component_counts/README.md) | Track the number of successful merges |
| [Minimum Cable Cost](./02_minimum_cable/README.md) | Process cables in increasing order of cost |
| [Flood Crossings](./03_flood_crossings/README.md) | Sort trips from highest water to lowest |

For a grid example, see [Number of Islands with Union-Find](../../neetcode_150/11_graphs/01_number_of_islands/05_union_find_disjoint_set/SOLUTION.md). The walkthrough shows how a new land cell can join two groups and why an edge inside one group leaves the count unchanged.

## Running the code

From the repository root, run the [tests](./tests.py) for all three problems.

```shell
python algorithms/union_find/tests.py
```

Run the story example to see two inputs in action.

```shell
python algorithms/union_find/03_flood_crossings/flood_crossings.py
```
