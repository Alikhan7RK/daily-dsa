"""LeetCode #103 — Binary Tree Zigzag Level Order Traversal (Medium)

Return the values level by level, left to right on the first level, right to
left on the next, and so on.

Idea (BFS with alternating direction):
    Do a normal level-order traversal, taking one whole level from the queue
    at a time. Children are always added left to right, so the queue order
    never changes; only the output for every second level is reversed.

Complexity:
    Time  O(n) — each node once (reversing a level is linear in its size).
    Space O(w) — w is the widest level.
"""

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def zigzag_level_order(root) -> list[list[int]]:
    if not root:
        return []
    levels = []
    queue = deque([root])
    left_to_right = True
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(level if left_to_right else level[::-1])
        left_to_right = not left_to_right
    return levels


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
    assert zigzag_level_order(from_level([3, 9, 20, None, None, 15, 7])) == [[3], [20, 9], [15, 7]]
    assert zigzag_level_order(from_level([1])) == [[1]]
    assert zigzag_level_order(None) == []
    assert zigzag_level_order(from_level([1, 2, 3, 4, 5, 6, 7, 8, 9])) == [
        [1], [3, 2], [4, 5, 6, 7], [9, 8]
    ]
    print("All tests passed.")
