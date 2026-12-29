# Idea: split s in the middle and count the vowels (either case) in each half;
# the halves are alike when the counts are equal.
# Time: O(n), Space: O(1)

VOWELS = set("aeiouAEIOU")


def count_vowels(part):
    return sum(ch in VOWELS for ch in part)


def halves_are_alike(s: str) -> bool:
    half = len(s) // 2
    return count_vowels(s[:half]) == count_vowels(s[half:])


if __name__ == "__main__":
    assert halves_are_alike("book") is True
    assert halves_are_alike("textbook") is False
    assert halves_are_alike("AbCdEfGh") is True  # capitals count
    assert halves_are_alike("xy") is True
    print("All tests passed.")
