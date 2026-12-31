# Idea: walk the list keeping the length of the strictly increasing run that
# ends here: extend it if the value went up, otherwise restart at 1.
# Time: O(n), Space: O(1)


def find_length_of_lcis(nums: list[int]) -> int:
    best = run = 0
    for i, x in enumerate(nums):
        run = run + 1 if i and x > nums[i - 1] else 1
        best = max(best, run)
    return best


if __name__ == "__main__":
    assert find_length_of_lcis([1, 3, 5, 4, 7]) == 3
    assert find_length_of_lcis([2, 2, 2, 2]) == 1  # must be strictly increasing
    assert find_length_of_lcis([]) == 0
    assert find_length_of_lcis([1, 2, 3, 4]) == 4
    print("All tests passed.")
