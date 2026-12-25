"""LeetCode #113 — Path Sum II (Medium)

Return every root-to-leaf path whose values add up to target_sum.

Idea (DFS with the current path):
    Walk the tree depth-first, keeping the path from the root to the current
    node and the sum still needed. At a leaf where the remaining sum is
    exactly the leaf's value, copy the path into the result. After visiting a
    node's children, remove it from the path again (backtracking), so one
    list serves the whole search.

Complexity:
    Time  O(n * h) — each node once, plus copying paths of length up to h.
    Space O(h) — recursion depth and the current path, not counting output.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def path_sum(root, target_sum: int) -> list[list[int]]:
    paths = []
    path = []

    def dfs(node, remaining):
        if not node:
            return
        path.append(node.val)
        if not node.left and not node.right and node.val == remaining:
            paths.append(path[:])
        else:
            dfs(node.left, remaining - node.val)
            dfs(node.right, remaining - node.val)
        path.pop()

    dfs(root, target_sum)
    return paths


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
    tree = from_level([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1])
    assert path_sum(tree, 22) == [[5, 4, 11, 2], [5, 8, 4, 5]]
    assert path_sum(from_level([1, 2, 3]), 5) == []
    assert path_sum(from_level([1, 2]), 1) == []  # the root is not a leaf
    assert path_sum(None, 0) == []
    assert path_sum(from_level([-2, None, -3]), -5) == [[-2, -3]]
    print("All tests passed.")
