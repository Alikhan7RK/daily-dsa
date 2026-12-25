"""LeetCode #111 — Minimum Depth of Binary Tree (Easy)

Return the number of nodes on the shortest path from the root down to a leaf.

Idea (BFS to the first leaf):
    Visit the tree level by level. The first leaf met is on the shallowest
    level, so its depth is the answer and the rest of the tree is never
    visited. Careful: a node with one child is not a leaf, so a missing child
    does not end a path.

Complexity:
    Time  O(n) — in the worst case every node is visited.
    Space O(w) — w is the widest level held in the queue.
"""

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def min_depth(root) -> int:
    if not root:
        return 0
    queue = deque([(root, 1)])
    while queue:
        node, depth = queue.popleft()
        if not node.left and not node.right:
            return depth
        for child in (node.left, node.right):
            if child:
                queue.append((child, depth + 1))
    return 0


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
    assert min_depth(from_level([3, 9, 20, None, None, 15, 7])) == 2
    assert min_depth(from_level([2, None, 3, None, 4, None, 5, None, 6])) == 5
    assert min_depth(None) == 0
    assert min_depth(from_level([1])) == 1
    assert min_depth(from_level([1, 2])) == 2  # the root alone is not a leaf
    print("All tests passed.")
