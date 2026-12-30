class TrieNode:
    def __init__(self):
        self.children: dict[str, "TrieNode"] = {}
        self.isWord = False
