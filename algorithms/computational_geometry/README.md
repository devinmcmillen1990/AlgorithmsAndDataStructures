[Back to Algorithms](../README.md)

# Computational Geometry

Integer points let us compare turns and distances exactly. The signed cross product (B − A) × (C − A) tells us whether C lies to the left of the directed line AB, on it or to its right. Squared distance also avoids square roots and preserves ordering.

## Worked example

```text
C (0, 2)     D (2, 2)

    P (1, 1)

A (0, 0)     B (2, 0)
A → B → C    2·2 − 0·0 = +4    left turn
A → C → B    0·0 − 2·2 = −4    right turn
```

The magnitude is twice the triangle area. The monotone chain algorithm sorts points and builds an upper and lower boundary. Remove the middle point of any non-left turn during each scan. Every point can be pushed and popped only once per scan. The four corners survive, while P is interior. Sorting dominates the O(n log n) construction.

[Step through an example](../explorer.html#computational_geometry) in a browser from a local copy. The [shared Python implementation](./computational_geometry.py) contains the reusable operations.

## Problems

| Problem | Key idea |
| --- | --- |
| [Enclosing Fence](./01_enclosing_fence/README.md) | Trace the convex hull and sum signed edge contributions |
| [Closest Pair](./02_closest_pair/README.md) | Split the x-sorted points in half and solve each half |
| [Radio Range](./03_radio_range/README.md) | Only hull vertices can form a farthest pair |

## Running the code

From the repository root, run the [tests](./tests.py) for all three problems.

```shell
python algorithms/computational_geometry/tests.py
```

Run the story example to see two inputs in action.

```shell
python algorithms/computational_geometry/03_radio_range/radio_range.py
```
