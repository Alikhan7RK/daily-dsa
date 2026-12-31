# Idea: put the roots in a set. For each word, try its prefixes from shortest
# to longest and swap in the first one that is a root.
# Time: O(L^2) per word of length L, Space: O(total root length)


def replace_words(dictionary: list[str], sentence: str) -> str:
    roots = set(dictionary)

    def shortest_root(word):
        for i in range(1, len(word) + 1):
            if word[:i] in roots:
                return word[:i]
        return word

    return " ".join(shortest_root(word) for word in sentence.split())


if __name__ == "__main__":
    assert replace_words(["cat", "bat", "rat"], "the cattle was rattled by the battery") == (
        "the cat was rat by the bat"
    )
    assert replace_words(["a", "b", "c"], "aadsfasf absbs bbab cadsfafs") == "a a b c"
    assert replace_words(["a", "aa"], "aaaa") == "a"  # shortest root wins
    assert replace_words(["xyz"], "hello world") == "hello world"
    print("All tests passed.")
