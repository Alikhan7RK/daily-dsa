# Idea: test the words in order with two pointers moving inward, and return
# the first one whose characters all match; "" if none is a palindrome.
# Time: O(total length), Space: O(1)


def is_palindrome(word):
    lo, hi = 0, len(word) - 1
    while lo < hi:
        if word[lo] != word[hi]:
            return False
        lo += 1
        hi -= 1
    return True


def first_palindrome(words: list[str]) -> str:
    return next((w for w in words if is_palindrome(w)), "")


if __name__ == "__main__":
    assert first_palindrome(["abc", "car", "ada", "racecar", "cool"]) == "ada"
    assert first_palindrome(["notapalindrome", "racecar"]) == "racecar"
    assert first_palindrome(["def", "ghi"]) == ""
    assert first_palindrome(["a"]) == "a"
    print("All tests passed.")
