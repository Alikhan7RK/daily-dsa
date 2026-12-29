# Idea: walk from the right keeping the largest value seen so far; each element
# is replaced by that max before the max is updated with the element itself.
# Time: O(n), Space: O(1) apart from the result


def replace_elements(arr: list[int]) -> list[int]:
    result = arr[:]
    best = -1
    for i in range(len(arr) - 1, -1, -1):
        result[i], best = best, max(best, arr[i])
    return result


if __name__ == "__main__":
    assert replace_elements([17, 18, 5, 4, 6, 1]) == [18, 6, 6, 6, 1, -1]
    assert replace_elements([400]) == [-1]
    assert replace_elements([1, 2, 3]) == [3, 3, -1]
    nums = [5, 1, 9, 2, 2, 7]
    assert replace_elements(nums) == [max(nums[i + 1:], default=-1) for i in range(len(nums))]
    print("All tests passed.")
