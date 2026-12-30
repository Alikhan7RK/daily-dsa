# Idea: split on single spaces, reverse each word's letters, and join with
# single spaces again, so word order and spacing stay the same.
# Time: O(n), Space: O(n)


def reverse_words(s: str) -> str:
    return " ".join(word[::-1] for word in s.split(" "))


if __name__ == "__main__":
    assert reverse_words("Let's take LeetCode contest") == "s'teL ekat edoCteeL tsetnoc"
    assert reverse_words("Mr Ding") == "rM gniD"
    assert reverse_words("a") == "a"
    print("All tests passed.")
