# Idea: process the tree level by level and record the maximum value of each
# level before moving on to the next one.
# Time: O(n), Space: O(w) for the widest level

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def from_level(vals):
    """Build a tree from a LeetCode-style level-order list (None = missing)."""
    if not vals:
        return None
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return nodes[0]


def largest_values(root) -> list[int]:
    result = []
    queue = deque([root] if root else [])
    while queue:
        best = float("-inf")
        for _ in range(len(queue)):
            node = queue.popleft()
            best = max(best, node.val)
            queue.extend(child for child in (node.left, node.right) if child)
        result.append(best)
    return result


if __name__ == "__main__":
    assert largest_values(from_level([1, 3, 2, 5, 3, None, 9])) == [1, 3, 9]
    assert largest_values(from_level([1, 2, 3])) == [1, 3]
    assert largest_values(None) == []
    assert largest_values(from_level([-5, -9, -7])) == [-5, -7]  # negatives
    print("All tests passed.")
