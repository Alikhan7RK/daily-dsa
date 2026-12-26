"""LeetCode #257 — Binary Tree Paths (Easy)

Return every root-to-leaf path as a string like "1->2->5".

Idea (DFS carrying the path so far):
    Walk the tree depth-first and pass down the list of values from the root.
    At a leaf, join the list with "->" and record it. Each call gets its own
    extended list, so nothing has to be undone afterwards.

Complexity:
    Time  O(n * h) — each node once, plus building paths of length up to h.
    Space O(h) — recursion depth, not counting output.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def binary_tree_paths(root) -> list[str]:
    paths = []

    def dfs(node, path):
        if not node:
            return
        path = path + [str(node.val)]
        if not node.left and not node.right:
            paths.append("->".join(path))
            return
        dfs(node.left, path)
        dfs(node.right, path)

    dfs(root, [])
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
    assert binary_tree_paths(from_level([1, 2, 3, None, 5])) == ["1->2->5", "1->3"]
    assert binary_tree_paths(from_level([1])) == ["1"]
    assert binary_tree_paths(None) == []
    assert binary_tree_paths(from_level([1, 2])) == ["1->2"]  # root is not a leaf
    assert binary_tree_paths(from_level([-1, 2, -3])) == ["-1->2", "-1->-3"]
    print("All tests passed.")
