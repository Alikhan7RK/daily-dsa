# Idea: binary search for the first letter strictly greater than target. If
# none is, the answer wraps around to the first letter.
# Time: O(log n), Space: O(1)


def next_greatest_letter(letters: list[str], target: str) -> str:
    lo, hi = 0, len(letters)
    while lo < hi:
        mid = (lo + hi) // 2
        if letters[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return letters[lo % len(letters)]


if __name__ == "__main__":
    assert next_greatest_letter(["c", "f", "j"], "a") == "c"
    assert next_greatest_letter(["c", "f", "j"], "c") == "f"  # strictly greater
    assert next_greatest_letter(["x", "x", "y", "y"], "z") == "x"  # wraps around
    letters = ["b", "d", "d", "m", "q"]
    for t in "abcdefghijklmnopqrstuvwxyz":
        expected = next((ch for ch in letters if ch > t), letters[0])
        assert next_greatest_letter(letters, t) == expected, t
    print("All tests passed.")
