# Idea: choose the first piece as any palindromic prefix, then partition the
# rest the same way; reaching the end gives one complete partition.
# Time: O(n * 2^n) in the worst case, Space: O(n) not counting the output


def partition(s: str) -> list[list[str]]:
    result = []

    def backtrack(start, parts):
        if start == len(s):
            result.append(parts[:])
            return
        for end in range(start + 1, len(s) + 1):
            piece = s[start:end]
            if piece == piece[::-1]:
                parts.append(piece)
                backtrack(end, parts)
                parts.pop()

    backtrack(0, [])
    return result


if __name__ == "__main__":
    assert partition("aab") == [["a", "a", "b"], ["aa", "b"]]
    assert partition("a") == [["a"]]
    assert len(partition("aaaa")) == 8  # every cut works: 2^3
    assert ["racecar"] in partition("racecar")
    print("All tests passed.")
