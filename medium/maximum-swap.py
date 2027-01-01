# Idea: remember each digit's last position; the first digit with a bigger one
# later swaps with the biggest such digit, at its last occurrence.
# Time: O(d) for d digits, Space: O(d)


def maximum_swap(num: int) -> int:
    digits = list(str(num))
    last = {d: i for i, d in enumerate(digits)}
    for i, d in enumerate(digits):
        for bigger in "9876543210":
            if bigger <= d:
                break
            if last.get(bigger, -1) > i:
                j = last[bigger]
                digits[i], digits[j] = digits[j], digits[i]
                return int("".join(digits))
    return num


if __name__ == "__main__":
    assert maximum_swap(2736) == 7236
    assert maximum_swap(9973) == 9973
    assert maximum_swap(1993) == 9913  # swap with the last 9
    assert maximum_swap(0) == 0
    for n in range(0, 5000):
        s = str(n)
        best = n
        for i in range(len(s)):
            for j in range(i + 1, len(s)):
                t = list(s)
                t[i], t[j] = t[j], t[i]
                best = max(best, int("".join(t)))
        assert maximum_swap(n) == best, n
    print("All tests passed.")
