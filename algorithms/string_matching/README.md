[Back to Algorithms](../README.md)

# String Matching

When a partial match fails, a suffix of the matched text may already be a useful prefix. Knuth–Morris–Pratt (KMP) uses that observation for one pattern. Aho–Corasick builds a trie of many patterns and uses failure links to transfer the same idea to a dictionary.

## Worked example

```text
patterns     he, she, hers
text         u s h e r s
states       ∅ s sh she her hers
                    ↘ he
matches          she, he    hers
```

After reading “she”, the state also ends with “he”. A terminal suffix link reports that match. When r arrives, the transition through “he” reaches “her”. No character of the text is reread. The shared automaton uses a fixed lowercase English alphabet, making a complete transition table linear in the number of trie nodes.

[Step through an example](../explorer.html#string_matching) in a browser from a local copy. The [shared Python implementation](./string_matching.py) contains the reusable operations.

## Problems

| Problem | Key idea |
| --- | --- |
| [All Overlapping Occurrences](./01_overlapping_matches/README.md) | KMP reuses the longest matching suffix after each match or mismatch |
| [Dictionary Positions](./02_dictionary_positions/README.md) | Search for all keywords in a single pass through the text |
| [Radio Transcript](./03_radio_transcript/README.md) | Process matches in order of their ending position |

## Running the code

From the repository root, run the [tests](./tests.py) for all three problems.

```shell
python algorithms/string_matching/tests.py
```

Run the story example to see two inputs in action.

```shell
python algorithms/string_matching/03_radio_transcript/radio_transcript.py
```
