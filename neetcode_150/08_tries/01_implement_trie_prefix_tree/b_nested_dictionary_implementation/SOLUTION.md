[Tries](../../README.md) / [Implement Trie (Prefix Tree)](../PROBLEM.md)

# Implement Trie (Prefix Tree) - Nested Dictionary Implementation

Each dictionary represents a prefix. The root is an empty dictionary at first. A letter key leads to the dictionary for the next prefix, and the special key `"#"` marks the end of a stored word.

During insertion, `current.setdefault(char, {})` returns the existing child dictionary if the letter is present. Otherwise, it stores and returns a new empty dictionary. Assigning that result to `current` advances one letter. Once the loop finishes, adding `"#"` marks the word and preserves any longer words below it.

Both queries stop at the first missing letter. If every letter is present, `startsWith` succeeds. For `search` to succeed, the final dictionary must also contain `"#"`.

## Worked Example

Insert `"car"` and `"cat"`, then insert the prefix they share.

| Call | Result | Notes |
| --- | --- | --- |
| `insert("car")` | `None` | Create dictionaries for `c`, `a`, and `r`. Add `"#"` under `r`. |
| `insert("cat")` | `None` | Reuse the path through `c` and `a`. Add a new branch for `t` and mark it. |
| `startsWith("ca")` | `True` | Both letters lead to existing dictionaries. |
| `search("ca")` | `False` | The dictionary for `"ca"` has keys `"r"` and `"t"` only. |
| `insert("ca")` | `None` | Add `"#"` alongside the two branches. |
| `search("ca")` | `True` | The shared dictionary now contains the end marker. |
| `search("car")` | `True` | The branch for `r` still has its own marker. |
| `search("cat")` | `True` | The branch for `t` also keeps its marker. |

The final root dictionary shows how one prefix can end a word and still have children.

```text
{
    "c": {
        "a": {
            "r": {"#": True},
            "t": {"#": True},
            "#": True
        }
    }
}
```

## Python Solution

The [Python implementation](./nested_dictionaries_solution.py) uses plain dictionaries for the root and every child.

```python
class NestedDictionariesSolution:
    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        current = self.root
        for char in word:
            current = current.setdefault(char, {})
        current["#"] = True

    def search(self, word: str) -> bool:
        current = self.root
        for char in word:
            if char not in current:
                return False
            current = current[char]
        return "#" in current

    def startsWith(self, prefix: str) -> bool:
        current = self.root
        for char in prefix:
            if char not in current:
                return False
            current = current[char]
        return True
```

For an input of length `L`, each operation takes `O(L)` time with constant-time dictionary lookups. Queries use `O(1)` extra space. Insertion stores up to `L` new dictionaries. The whole trie uses `O(T)` space, where `T` counts the root dictionary and one dictionary per distinct nonempty prefix. Each dictionary holds at most one end marker.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why is `"#"` a safe marker? | Inputs contain only lowercase English letters. If words could include `"#"`, a dedicated object key or the [trie node implementation](../a_trie_node_implementation/SOLUTION.md) would keep the end marker separate from the letters. |
| Why avoid `setdefault` during lookups? | A miss would create a new path. After a failed search for `"sun"`, a later `startsWith("sun")` could incorrectly return `True`. |
| Does `setdefault` allocate a dictionary for an existing letter? | Python evaluates `{}` on every iteration. When the letter already exists, the temporary dictionary is discarded and the stored one is returned. |
| How could we count repeated insertions? | Store an integer at `"#"` and increment it each time the word is inserted. |
| Would a set of complete words work? | A set supports exact membership. To answer a prefix query with just that set, we may have to check every stored word. |

[Back to Implement Trie (Prefix Tree)](../PROBLEM.md)
