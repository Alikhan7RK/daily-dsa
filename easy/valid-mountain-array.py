# Idea: walk up while values strictly rise, then down while they strictly fall.
# It is a mountain if the peak is not at either end and the walk reaches the end.
# Time: O(n), Space: O(1)


def valid_mountain_array(arr: list[int]) -> bool:
    n, i = len(arr), 0
    while i + 1 < n and arr[i] < arr[i + 1]:
        i += 1
    if i == 0 or i == n - 1:
        return False
    while i + 1 < n and arr[i] > arr[i + 1]:
        i += 1
    return i == n - 1


if __name__ == "__main__":
    assert valid_mountain_array([2, 1]) is False
    assert valid_mountain_array([3, 5, 5]) is False  # flat top
    assert valid_mountain_array([0, 3, 2, 1]) is True
    assert valid_mountain_array([0, 1, 2]) is False  # never goes down
    assert valid_mountain_array([1, 3, 2, 4]) is False  # goes up again
    print("All tests passed.")
