# Idea: cost[i][j] is the cheapest way to make the first i and j characters
# equal: keep a matching pair for free, otherwise delete one and pay its code.
# Time: O(m * n), Space: O(n) for one row


def minimum_delete_sum(s1: str, s2: str) -> int:
    prev = [0]
    for ch in s2:
        prev.append(prev[-1] + ord(ch))
    for a in s1:
        cur = [prev[0] + ord(a)]
        for j, b in enumerate(s2, 1):
            if a == b:
                cur.append(prev[j - 1])
            else:
                cur.append(min(prev[j] + ord(a), cur[j - 1] + ord(b)))
        prev = cur
    return prev[-1]


if __name__ == "__main__":
    assert minimum_delete_sum("sea", "eat") == 231  # delete s and t
    assert minimum_delete_sum("delete", "leet") == 403
    assert minimum_delete_sum("", "ab") == ord("a") + ord("b")
    assert minimum_delete_sum("abc", "abc") == 0
    print("All tests passed.")
