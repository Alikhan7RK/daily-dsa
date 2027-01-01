# Idea: walk the string run by run; a run of the same letter with length 3 or
# more is a large group, reported by its start and end index.
# Time: O(n), Space: O(1) apart from the result


def large_group_positions(s: str) -> list[list[int]]:
    groups = []
    start = 0
    for i in range(1, len(s) + 1):
        if i == len(s) or s[i] != s[start]:
            if i - start >= 3:
                groups.append([start, i - 1])
            start = i
    return groups


if __name__ == "__main__":
    assert large_group_positions("abbxxxxzzy") == [[3, 6]]
    assert large_group_positions("abc") == []
    assert large_group_positions("abcdddeeeeaabbbcd") == [[3, 5], [6, 9], [12, 14]]
    assert large_group_positions("aaa") == [[0, 2]]  # run at the very end
    print("All tests passed.")
