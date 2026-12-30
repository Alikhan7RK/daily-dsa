# Idea: put the jewel types in a set, then count the stones whose type is in
# it; each lookup is O(1).
# Time: O(j + s), Space: O(j)


def num_jewels_in_stones(jewels: str, stones: str) -> int:
    kinds = set(jewels)
    return sum(stone in kinds for stone in stones)


if __name__ == "__main__":
    assert num_jewels_in_stones("aA", "aAAbbbb") == 3
    assert num_jewels_in_stones("z", "ZZ") == 0  # case matters
    assert num_jewels_in_stones("abc", "") == 0
    print("All tests passed.")
