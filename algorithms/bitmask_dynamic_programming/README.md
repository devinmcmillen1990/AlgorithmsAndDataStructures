[Back to Algorithms](../README.md)

# Bitmask Dynamic Programming

Use one bit per item to make a subset into an integer table index. Two different histories can share an answer when their future choices depend only on the same subset and any extra state, such as the last city. This is useful for small sets, typically up to about 15–20 items depending on the recurrence.

## Worked example

```text
bits    chosen items    next possible masks
000     none            001, 010, 100
001     A               011, 101
010     B               011, 110
011     A, B            111
```

The histories A then B and B then A both reach mask 011. Counting problems add the contributions. Optimization problems retain the cheapest state with the same future options. Isolate the lowest set bit using mask & -mask. Clearing it with XOR lets us visit only the choices that exist. Every proper submask has a smaller numeric value.

[Step through an example](../explorer.html#bitmask_dynamic_programming) in a browser from a local copy. The [shared Python implementation](./bitmask_dynamic_programming.py) contains the reusable operations.

## Problems

| Problem | Key idea |
| --- | --- |
| [Count Perfect Assignments](./01_perfect_assignments/README.md) | Let the mask record assigned projects |
| [Shortest Round Trip](./02_shortest_tour/README.md) | Keep both the visited set and the last city |
| [Freight Elevator](./03_freight_elevator/README.md) | For each subset keep the smallest pair (trips, load of last trip) in lexicographic order |

## Running the code

From the repository root, run the [tests](./tests.py) for all three problems.

```shell
python algorithms/bitmask_dynamic_programming/tests.py
```

Run the story example to see two inputs in action.

```shell
python algorithms/bitmask_dynamic_programming/03_freight_elevator/freight_elevator.py
```
