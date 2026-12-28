# Idea: sort the athletes' indices by score, highest first; the position in
# that order is the rank, and the top three get medal names instead.
# Time: O(n log n), Space: O(n)


def find_relative_ranks(score: list[int]) -> list[str]:
    medals = ["Gold Medal", "Silver Medal", "Bronze Medal"]
    ranks = [""] * len(score)
    order = sorted(range(len(score)), key=lambda i: score[i], reverse=True)
    for place, i in enumerate(order):
        ranks[i] = medals[place] if place < 3 else str(place + 1)
    return ranks


if __name__ == "__main__":
    assert find_relative_ranks([5, 4, 3, 2, 1]) == [
        "Gold Medal", "Silver Medal", "Bronze Medal", "4", "5"
    ]
    assert find_relative_ranks([10, 3, 8, 9, 4]) == [
        "Gold Medal", "5", "Bronze Medal", "Silver Medal", "4"
    ]
    assert find_relative_ranks([7]) == ["Gold Medal"]
    assert find_relative_ranks([1, 2]) == ["Silver Medal", "Gold Medal"]
    print("All tests passed.")
