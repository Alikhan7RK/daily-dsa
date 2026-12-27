# Idea: scan nums2 with a stack of values still waiting for a greater one; each
# new value answers every smaller value on top. Then look up nums1 in a map.
# Time: O(n + m), Space: O(m) for m = len(nums2)


def next_greater_element(nums1: list[int], nums2: list[int]) -> list[int]:
    next_greater = {}  # value -> first greater value to its right
    stack = []  # decreasing values with no answer yet
    for x in nums2:
        while stack and stack[-1] < x:
            next_greater[stack.pop()] = x
        stack.append(x)
    return [next_greater.get(x, -1) for x in nums1]


if __name__ == "__main__":
    assert next_greater_element([4, 1, 2], [1, 3, 4, 2]) == [-1, 3, -1]
    assert next_greater_element([2, 4], [1, 2, 3, 4]) == [3, -1]
    assert next_greater_element([5, 3, 1], [5, 3, 1, 4]) == [-1, 4, 4]
    assert next_greater_element([1], [1]) == [-1]
    print("All tests passed.")
