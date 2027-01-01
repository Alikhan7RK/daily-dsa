# Idea: give each person +1 for being trusted and -1 for trusting someone.
# The judge is trusted by everyone else and trusts nobody: score n - 1.
# Time: O(n + t), Space: O(n)


def find_judge(n: int, trust: list[list[int]]) -> int:
    score = [0] * (n + 1)
    for a, b in trust:
        score[a] -= 1
        score[b] += 1
    for person in range(1, n + 1):
        if score[person] == n - 1:
            return person
    return -1


if __name__ == "__main__":
    assert find_judge(2, [[1, 2]]) == 2
    assert find_judge(3, [[1, 3], [2, 3]]) == 3
    assert find_judge(3, [[1, 3], [2, 3], [3, 1]]) == -1  # the judge trusts someone
    assert find_judge(1, []) == 1
    assert find_judge(3, [[1, 2], [2, 3]]) == -1
    print("All tests passed.")
