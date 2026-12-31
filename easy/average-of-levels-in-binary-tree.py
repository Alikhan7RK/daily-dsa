# Idea: process the tree one level at a time with a queue, summing the values
# of the level and dividing by how many nodes it has.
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


def average_of_levels(root) -> list[float]:
    averages = []
    queue = deque([root] if root else [])
    while queue:
        size, total = len(queue), 0
        for _ in range(size):
            node = queue.popleft()
            total += node.val
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        averages.append(total / size)
    return averages


if __name__ == "__main__":
    assert average_of_levels(from_level([3, 9, 20, None, None, 15, 7])) == [3.0, 14.5, 11.0]
    assert average_of_levels(from_level([3, 9, 20, 15, 7])) == [3.0, 14.5, 11.0]
    assert average_of_levels(None) == []
    assert average_of_levels(from_level([1, 2])) == [1.0, 2.0]
    print("All tests passed.")
