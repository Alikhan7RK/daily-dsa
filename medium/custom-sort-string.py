# Idea: count the letters of s, write the letters in the order given by
# `order`, each as many times as it appears, then add the letters not listed.
# Time: O(n), Space: O(1) (26 letters)

from collections import Counter


def custom_sort_string(order: str, s: str) -> str:
    counts = Counter(s)
    parts = [ch * counts.pop(ch, 0) for ch in order]
    parts += [ch * c for ch, c in counts.items()]
    return "".join(parts)


if __name__ == "__main__":
    out = custom_sort_string("cba", "abcd")
    assert out[:3] == "cba" and sorted(out) == list("abcd")
    out = custom_sort_string("bcafg", "abcd")
    assert out[:3] == "bca" and sorted(out) == list("abcd")
    assert custom_sort_string("ba", "aabbx") == "bbaax"
    print("All tests passed.")
