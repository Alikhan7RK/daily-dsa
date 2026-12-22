"""LeetCode #208 — Implement Trie (Prefix Tree) (Medium)

Design a structure that stores words and supports insert(word), search(word)
for a whole word, and starts_with(prefix) for any stored word with that prefix.

Idea (tree of characters):
    Each node maps a character to a child node, so words with a common prefix
    share the same path from the root. Inserting walks down the path and creates
    the missing nodes, then flags the last one as the end of a word. Both
    queries walk the same way, but search also requires that flag.

Complexity:
    Time  O(L) — per operation, L = length of the word or prefix.
    Space O(total characters) — at most one node per inserted character.
"""


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_word = True

    def _find(self, prefix: str):
        """Return the node at the end of prefix, or None if the path breaks."""
        node = self.root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def search(self, word: str) -> bool:
        node = self._find(word)
        return node is not None and node.is_word

    def starts_with(self, prefix: str) -> bool:
        return self._find(prefix) is not None


if __name__ == "__main__":
    trie = Trie()
    assert trie.search("a") is False  # empty trie
    trie.insert("apple")
    assert trie.search("apple") is True
    assert trie.search("app") is False  # only a prefix so far
    assert trie.starts_with("app") is True
    trie.insert("app")
    assert trie.search("app") is True
    assert trie.starts_with("apples") is False  # longer than any stored word
    print("All tests passed.")
