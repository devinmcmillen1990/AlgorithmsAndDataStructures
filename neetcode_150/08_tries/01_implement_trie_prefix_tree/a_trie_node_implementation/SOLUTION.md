[Tries](../../README.md) / [Implement Trie (Prefix Tree)](../PROBLEM.md)

# Implement Trie (Prefix Tree) - Trie Node Implementation

Start at the root, which represents the empty prefix. Each `TrieNode` has a `children` dictionary that maps a letter to the next node. Following `d` and then `o` reaches the node for `"do"`. Its `isWord` flag tells us whether anyone inserted `"do"` as a complete word.

`insert` follows existing links and creates a node whenever a link is missing. It sets `isWord` on the final node, leaving that node's children intact. This lets a short word share its entire path with a longer one.

Both queries follow the same links and return `False` at the first missing letter. If the whole path exists, `startsWith` can return `True` immediately. The extra check in `search` is what distinguishes a stored word from a prefix.

## Worked Example

Start with an empty trie and insert `"dog"` before `"do"`.

| Call | Result | Notes |
| --- | --- | --- |
| `insert("dog")` | `None` | Create the path through `d`, `o`, and `g`. Mark only the node for `"dog"`. |
| `search("dog")` | `True` | The path ends at a marked node. |
| `search("do")` | `False` | The path exists, but `isWord` is still `False` at `o`. |
| `startsWith("do")` | `True` | Reaching `o` is enough for a prefix query. |
| `insert("do")` | `None` | Reuse both nodes and set `isWord` at `o`. The link to `g` stays in place. |
| `search("do")` | `True` | The node for `"do"` is now marked. |

The final trie has two word endings, shown with `*`. Each letter labels the step from its parent.

```text
(root)
  |
  d
  |
  o *  "do"
  |
  g *  "dog"
```

## Python Solution

The [shared node model](../../../models/trie_node.py) gives each node its own dictionary and word flag.

```python
class TrieNode:
    def __init__(self):
        self.children: dict[str, "TrieNode"] = {}
        self.isWord = False
```

The [trie implementation](./trie_node_implementation_solution.py) creates a separate root for each instance.

```python
from neetcode_150.models.trie_node import TrieNode


class TrieNodeImplementationSolution:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        current = self.root
        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
        current.isWord = True

    def search(self, word: str) -> bool:
        current = self.root
        for char in word:
            if char not in current.children:
                return False
            current = current.children[char]
        return current.isWord

    def startsWith(self, prefix: str) -> bool:
        current = self.root
        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]
        return True
```

For an input of length `L`, each operation takes `O(L)` time with constant-time dictionary lookups. Both queries use `O(1)` extra space. Insertion adds up to `L` nodes, one per missing letter. The whole trie uses `O(T)` space, where `T` counts the root and one node for each distinct nonempty prefix.

## Follow-up Questions

| Question | Answer |
| --- | --- |
| Why can't we identify words by checking for leaves? | The node for `"do"` has a child for `g` and still ends a word. Its flag records that fact independently of its children. |
| What happens if we insert the same word twice? | The second insertion follows the existing path and sets the same flag to `True` again. It creates no new nodes. |
| How would you find autocomplete suggestions? | Follow the prefix, then traverse the subtree below it. Include the prefix itself if its node is marked, and collect each longer word at a marked descendant. |
| How would you delete a word? | Clear its final flag, then work back toward the root. Remove a node only while it has no children and no word flag. Stop at the root or the first node still in use. |
| Can we store the flag without a node class? | The [nested dictionary implementation](../b_nested_dictionary_implementation/SOLUTION.md) stores a special key alongside the child letters. |

[Back to Implement Trie (Prefix Tree)](../PROBLEM.md)
