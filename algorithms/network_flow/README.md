[Back to Algorithms](../README.md)

# Network Flow

A flow moves units from a source to a sink along directed edges with upper bounds. At every intermediate vertex, inflow equals outflow. A residual edge represents unused capacity. Its reverse edge lets a later path undo earlier decisions. Dinic’s algorithm groups augmenting paths by their length.

## Worked example

```text
       3       2
   s ────▶ a ────▶ t
   │       │       ▲
 2 │     1 │       │ 3
   └─────▶ b ──────┘

first level graph    s → a → t   2 units
                     s → b → t   2 units
next level graph     s → a → b → t   1 unit
```

A breadth-first search assigns levels using positive residual capacity. Send flow only to the next level until no such path remains, then rebuild the levels. Here all five units leaving s reach t. After the final search, the reachable vertices define a minimum cut. Its forward capacity equals the maximum flow. A general graph with V vertices and E edges takes O(V²E) time and O(V + E) space, including the explicit path stack.

[Step through an example](../explorer.html#network_flow) in a browser from a local copy. The [shared Python implementation](./network_flow.py) contains the reusable operations.

## Problems

| Problem | Key idea |
| --- | --- |
| [Edge-Disjoint Paths](./01_edge_disjoint_paths/README.md) | Assign unit capacity to each directed edge |
| [Cover the Most Shifts](./02_shift_matching/README.md) | Use unit capacities on source-to-worker, worker-to-shift and shift-to-sink arcs |
| [Research Grants](./03_research_grants/README.md) | Turn lost profits and accepted costs into cut capacities |

## Running the code

From the repository root, run the [tests](./tests.py) for all three problems.

```shell
python algorithms/network_flow/tests.py
```

Run the story example to see two inputs in action.

```shell
python algorithms/network_flow/03_research_grants/research_grants.py
```
