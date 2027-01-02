# Idea: count how many zeros fit, then copy from the back: each value moves right
# by the number of zeros before it, and a zero is written twice.
# Time: O(n), Space: O(1) (in place on a copy here)


def duplicate_zeros(arr: list[int]) -> list[int]:
    arr = arr[:]
    n = len(arr)
    zeros = arr.count(0)
    for i in range(n - 1, -1, -1):
        j = i + zeros  # where arr[i] lands in the stretched list
        if arr[i] == 0:
            if j < n:
                arr[j] = 0
            zeros -= 1
            j -= 1
        if j < n:
            arr[j] = arr[i]
    return arr


def simple(arr):
    out = []
    for x in arr:
        out += [0, 0] if x == 0 else [x]
    return out[:len(arr)]


if __name__ == "__main__":
    import random

    assert duplicate_zeros([1, 0, 2, 3, 0, 4, 5, 0]) == [1, 0, 0, 2, 3, 0, 0, 4]
    assert duplicate_zeros([1, 2, 3]) == [1, 2, 3]
    assert duplicate_zeros([0, 0, 0]) == [0, 0, 0]
    assert duplicate_zeros([8, 4, 5, 0, 0, 0, 0, 7]) == [8, 4, 5, 0, 0, 0, 0, 0]
    rng = random.Random(1089)
    for _ in range(500):
        arr = [rng.choice([0, 0, 1, 2, 3]) for _ in range(rng.randint(1, 10))]
        assert duplicate_zeros(arr) == simple(arr), arr
    print("All tests passed.")
