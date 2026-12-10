"""LeetCode #102 — Binary Tree Level Order Traversal (Medium)

Return the tree's values level by level, left to right, as a list of lists.

Idea (BFS with a queue):
    Start with the root in a queue. Each round, the queue holds exactly one
    level: record its values and replace it with all their children, left
    before right. Repeat until the queue is empty.

Complexity:
    Time  O(n) — every node is visited once.
    Space O(w) — the queue holds one level; w is the tree's widest level.
"""

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def level_order(root) -> list[list[int]]:
    if not root:
        return []
    result, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result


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


if __name__ == "__main__":
    assert level_order(from_level([3, 9, 20, None, None, 15, 7])) == [[3], [9, 20], [15, 7]]
    assert level_order(from_level([1])) == [[1]]
    assert level_order(None) == []
    assert level_order(from_level([1, 2, None, 3])) == [[1], [2], [3]]
    assert level_order(from_level([1, 2, 3, 4, 5, 6, 7])) == [[1], [2, 3], [4, 5, 6, 7]]
    print("All tests passed.")
