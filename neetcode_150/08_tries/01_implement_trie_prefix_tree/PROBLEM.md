[Back to Tries](../README.md)

# Implement Trie (Prefix Tree)

[View this problem on NeetCode](https://neetcode.io/problems/implement-prefix-tree/question?list=neetcode150)

**Topics** Hash Table, String, Design, Trie

A trie stores words along paths of characters. Words that begin with the same letters share the first part of their paths. For example, `"car"` and `"cat"` share `"ca"` and then branch at the last letter.

Implement a `PrefixTree` that starts empty and supports three operations.

| Operation | Behavior |
| --- | --- |
| `insert(word)` | Store the word and return `None`. Inserting a word again leaves it stored. |
| `search(word)` | Return `True` if the complete word has been inserted. Otherwise return `False`. |
| `startsWith(prefix)` | Return `True` if any stored word begins with the prefix, including an exact match. Otherwise return `False`. |

## Examples

Each example starts with a fresh trie. Each input pair gives the method and its argument. The output lists the results in order, with JSON `null` representing Python's `None`.

```text
Input: [
  ["insert", "dog"],
  ["search", "dog"],
  ["search", "do"],
  ["startsWith", "do"],
  ["insert", "do"],
  ["search", "do"]
]
Output: [null, true, false, true, null, true]
```

After inserting `"dog"`, the path to `"do"` exists. Only after inserting `"do"` does it count as a complete word.

```text
Input: [
  ["insert", "car"],
  ["insert", "cat"],
  ["startsWith", "ca"],
  ["search", "ca"],
  ["insert", "ca"],
  ["search", "ca"],
  ["search", "car"],
  ["search", "cat"]
]
Output: [null, null, true, false, null, true, true, true]
```

Inserting `"ca"` marks the shared prefix as a word. Both longer words remain searchable.

## Constraints

- `1 <= word.length, prefix.length <= 1,000`
- Words and prefixes contain only lowercase English letters (`a` through `z`).

## Solutions

- [Trie Node Implementation](./a_trie_node_implementation/SOLUTION.md)
- [Nested Dictionary Implementation](./b_nested_dictionary_implementation/SOLUTION.md)

The first solution uses the shared [TrieNode](../../models/trie_node.py) class. The second stores the same information in nested Python dictionaries. To run either version on NeetCode, use the class name from its starter code. For the first version, include the `TrieNode` definition in place of the repository import.

## Running the Python Tests

From the `neetcode_150` folder, run the following command to test both solutions.

```shell
python 08_tries/01_implement_trie_prefix_tree/tests.py
```

Each solution runs every sequence in [`test_cases.json`](./test_cases.json) on a fresh trie. Additional tests cover 1,000-character words, all 26 letters branching after a shared 999-character prefix, and independent trie instances.
