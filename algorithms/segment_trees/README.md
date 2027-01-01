[Back to Algorithms](../README.md)

# Segment Trees

A segment tree stores a summary for each interval. Combine neighboring summaries with an associative operation, such as addition, maximum or function composition. Each point update changes only the ancestors of one leaf. Each range query reads at most two boundary nodes per level.

## Worked example

```text
               16
           /        \
          5          11
        /   \      /    \
       2     3    7      4
index  0     1    2      3

sum [1, 4) = 3 + 11 = 14
```

The half-open range excludes index 4. The node containing 7 and 4 is fully covered, so the query can use 11 at once. Changing index 2 to 1 changes that node to 5 and the root to 10. Pad unused leaves with the identity. With constant-size summaries, building costs O(n) time and space. Queries and point replacements take O(log(n + 1)) time.

[Step through an example](../explorer.html#segment_trees) in a browser from a local copy. The [shared Python implementation](./segment_trees.py) contains the reusable operations.

## Problems

| Problem | Key idea |
| --- | --- |
| [Mutable Range Sum](./01_mutable_range_sum/README.md) | Keep the total for each interval |
| [Editable Transformation Pipeline](./02_affine_pipeline/README.md) | Store a composed function as two coefficients |
| [Hotel Bookings](./03_hotel_bookings/README.md) | Store the maximum vacancy below each node |

## Running the code

From the repository root, run the [tests](./tests.py) for all three problems.

```shell
python algorithms/segment_trees/tests.py
```

Run the story example to see two inputs in action.

```shell
python algorithms/segment_trees/03_hotel_bookings/hotel_bookings.py
```
