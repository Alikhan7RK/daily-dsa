# Idea: store words in a trie. Searching walks it letter by letter; a "." tries
# every child, so the search branches only at wildcards.
# Time: O(L) to add, O(26^L) worst case to search, Space: O(total letters)


class WordDictionary:
    def __init__(self):
        self.root = {}

    def add_word(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = True

    def search(self, word: str) -> bool:
        def dfs(node, i):
            if i == len(word):
                return "$" in node
            if word[i] == ".":
                return any(dfs(child, i + 1) for key, child in node.items() if key != "$")
            return word[i] in node and dfs(node[word[i]], i + 1)

        return dfs(self.root, 0)


if __name__ == "__main__":
    import re

    d = WordDictionary()
    for w in ("bad", "dad", "mad"):
        d.add_word(w)
    assert d.search("pad") is False
    assert d.search("bad") is True
    assert d.search(".ad") is True
    assert d.search("b..") is True
    assert d.search("ba") is False  # prefix only
    assert d.search("....") is False
    words = ["a", "ab", "abc", "bca", "cab"]
    d = WordDictionary()
    for w in words:
        d.add_word(w)
    for pattern in ("a", ".", "..", "a.c", ".a.", "...", "c..", "b"):
        assert d.search(pattern) == any(re.fullmatch(pattern, w) for w in words), pattern
    print("All tests passed.")
