# Idea: one pass from the left records the distance to the last c seen; a pass
# from the right does the same the other way and keeps the smaller distance.
# Time: O(n), Space: O(1) apart from the result


def shortest_to_char(s: str, c: str) -> list[int]:
    n = len(s)
    result = [n] * n
    last = -n
    for i in range(n):
        if s[i] == c:
            last = i
        result[i] = i - last
    last = 2 * n
    for i in range(n - 1, -1, -1):
        if s[i] == c:
            last = i
        result[i] = min(result[i], last - i)
    return result


if __name__ == "__main__":
    assert shortest_to_char("loveleetcode", "e") == [3, 2, 1, 0, 1, 0, 0, 1, 2, 2, 1, 0]
    assert shortest_to_char("aaab", "b") == [3, 2, 1, 0]
    assert shortest_to_char("b", "b") == [0]
    s = "abcacbbac"
    expected = [min(abs(i - j) for j, ch in enumerate(s) if ch == "c") for i in range(len(s))]
    assert shortest_to_char(s, "c") == expected
    print("All tests passed.")
