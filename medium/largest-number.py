# Idea: a should come before b when a + b > b + a as strings. Sorting with
# that comparison gives the largest concatenation; all zeros becomes "0".
# Time: O(n log n) comparisons, Space: O(n)

from functools import cmp_to_key


def largest_number(nums: list[int]) -> str:
    words = [str(x) for x in nums]
    words.sort(key=cmp_to_key(lambda a, b: (b + a > a + b) - (b + a < a + b)))
    return "0" if words[0] == "0" else "".join(words)


if __name__ == "__main__":
    import random
    from itertools import permutations

    assert largest_number([10, 2]) == "210"
    assert largest_number([3, 30, 34, 5, 9]) == "9534330"
    assert largest_number([0, 0]) == "0"
    assert largest_number([1]) == "1"
    rng = random.Random(179)
    for _ in range(200):
        nums = [rng.choice([0, 1, 3, 9, 10, 30, 34, 121, 12]) for _ in range(rng.randint(1, 5))]
        best = max(int("".join(map(str, p))) for p in permutations(nums))
        assert largest_number(nums) == str(best), nums
    print("All tests passed.")
