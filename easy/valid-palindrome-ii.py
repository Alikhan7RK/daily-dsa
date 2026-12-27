# Idea: move two pointers inward; at the first mismatch one of the two characters
# must be deleted, so check whether skipping either leaves a palindrome.
# Time: O(n), Space: O(1)


def valid_palindrome(s: str) -> bool:
    def is_palindrome(left: int, right: int) -> bool:
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True

    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return is_palindrome(left + 1, right) or is_palindrome(left, right - 1)
        left += 1
        right -= 1
    return True


if __name__ == "__main__":
    assert valid_palindrome("aba")  # no deletion needed
    assert valid_palindrome("abca")
    assert not valid_palindrome("abc")
    assert valid_palindrome("deeee")  # delete on the left
    assert valid_palindrome("eeeed")  # delete on the right
    print("All tests passed.")
