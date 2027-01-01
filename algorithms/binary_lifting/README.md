[Back to Algorithms](../README.md)

# Binary Lifting

When every state has one successor, a jump table can answer many “where will I land?” queries. Like matrix exponentiation, it builds powers of two by composing a rule with itself. One table entry holds a destination. It takes two lookups to double a jump.

## Worked example

```text
node           0   1   2   3   4
one step       1   2   3   4   2
two steps      2   3   4   2   3
four steps     4   2   3   4   2

0 --1--> 1 --4--> 2
```

In the two-step row, node 0 goes to 2 because the first row takes 0 to 1 and then 1 to 2. Five is binary 101, so use rows 0 and 2. Read the next jump from the current node, which may have changed. For n nodes and a maximum query K, store one row per bit of K. A missing ancestor uses −1. We check it before indexing because Python treats −1 as a real index.

[Step through an example](../explorer.html#binary_lifting) in a browser from a local copy. The [shared Python implementation](./binary_lifting.py) contains the reusable operations.

## Problems

| Problem | Key idea |
| --- | --- |
| [Kth Ancestor](./01_kth_ancestor/README.md) | Stop lifting as soon as an ancestor is missing |
| [Lowest Common Ancestor](./02_lowest_common_ancestor/README.md) | Lift the deeper node to the same depth as the other |
| [Relay Routes](./03_relay_routes/README.md) | Precompute jumps through the largest requested duration |

## Running the code

From the repository root, run the [tests](./tests.py) for all three problems.

```shell
python algorithms/binary_lifting/tests.py
```

Run the story example to see two inputs in action.

```shell
python algorithms/binary_lifting/03_relay_routes/relay_routes.py
```
