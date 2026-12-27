# Idea: sort both lists and give each cookie, smallest first, to the least
# greedy child still waiting; a cookie too small for that child fits nobody.
# Time: O(n log n + m log m), Space: O(n + m) for the sorted copies


def find_content_children(greed: list[int], sizes: list[int]) -> int:
    greed = sorted(greed)
    content = 0
    for size in sorted(sizes):
        if content < len(greed) and size >= greed[content]:
            content += 1
    return content


if __name__ == "__main__":
    assert find_content_children([1, 2, 3], [1, 1]) == 1
    assert find_content_children([1, 2], [1, 2, 3]) == 2
    assert find_content_children([10, 9, 8, 7], [5, 6, 7, 8]) == 2
    assert find_content_children([1, 2], []) == 0  # no cookies
    print("All tests passed.")
