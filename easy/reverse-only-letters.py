# Idea: move two pointers inward, skipping anything that is not a letter, and
# swap the letters they stop on; other characters stay where they are.
# Time: O(n), Space: O(n) for the list of characters


def reverse_only_letters(s: str) -> str:
    chars = list(s)
    lo, hi = 0, len(chars) - 1
    while lo < hi:
        if not chars[lo].isalpha():
            lo += 1
        elif not chars[hi].isalpha():
            hi -= 1
        else:
            chars[lo], chars[hi] = chars[hi], chars[lo]
            lo += 1
            hi -= 1
    return "".join(chars)


if __name__ == "__main__":
    assert reverse_only_letters("ab-cd") == "dc-ba"
    assert reverse_only_letters("a-bC-dEf-ghIj") == "j-Ih-gfE-dCba"
    assert reverse_only_letters("Test1ng-Leet=code-Q!") == "Qedo1ct-eeLg=ntse-T!"
    assert reverse_only_letters("7_28]") == "7_28]"  # no letters
    print("All tests passed.")
