[Back to Algorithms](../README.md)

# Markov Chains

A Markov state summarizes everything that changes the probabilities of the next step. Use the same column convention as the matrix exponentiation chapter. Entry P[i][j] is the probability of moving **from j to i**. Here integer weights describe equally likely tickets in each column. Divide by the column total to obtain probabilities.

## Worked example

```text
               from
              A    B
to A         1/2   0
to B         1/2   1

start [1, 0] → [1/2, 1/2] → [1/4, 3/4]
```

After two transitions, state B holds three quarters of the probability. For a fixed deadline use P raised to the number of steps. An eventual outcome or a waiting time calls for a different equation. Let E be the expected number of transitions until B. Then E(B) = 0 and E(A) = 1 + E(A)/2, so E(A) = 2. The shared solver builds these equations for every state and eliminates one variable at a time with exact rational arithmetic. Every state must be able to reach a stopping state for this solver to have a unique finite answer.

[Step through an example](../explorer.html#markov_chains) in a browser from a local copy. The [shared Python implementation](./markov_chains.py) contains the reusable operations.

## Problems

| Problem | Key idea |
| --- | --- |
| [State Forecast](./01_state_forecast/README.md) | Use matrix exponentiation to jump to the requested step |
| [Reach the Goal First](./02_finish_probability/README.md) | Give success value 1 and failure value 0 |
| [Inspection Queue](./03_inspection_queue/README.md) | Charge one minute for each transition before release |

## Running the code

From the repository root, run the [tests](./tests.py) for all three problems.

```shell
python algorithms/markov_chains/tests.py
```

Run the story example to see two inputs in action.

```shell
python algorithms/markov_chains/03_inspection_queue/inspection_queue.py
```
