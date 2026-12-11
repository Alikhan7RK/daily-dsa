"""LeetCode #230 — Kth Smallest Element in a BST (Medium)

Return the kth smallest value in a binary search tree (k counts from 1).

Idea (inorder traversal, stop at k):
    Visiting a BST in order (left, node, right) gives its values from smallest
    to largest. Keep the path on an explicit stack: go left as far as
    possible, pop a node, then continue in its right subtree. The kth popped
    node is the answer, so the traversal can stop there.

Complexity:
    Time  O(h + k) — down to the smallest node, then k pops.
    Space O(h) — the stack holds one path, h = tree height.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def kth_smallest(root, k: int) -> int:
    stack, node = [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right
    raise ValueError("k is larger than the number of nodes")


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
    assert kth_smallest(from_level([3, 1, 4, None, 2]), 1) == 1
    assert kth_smallest(from_level([5, 3, 6, 2, 4, None, None, 1]), 3) == 3
    assert kth_smallest(from_level([5, 3, 6, 2, 4, None, None, 1]), 6) == 6  # the maximum
    assert kth_smallest(from_level([1]), 1) == 1
    assert kth_smallest(from_level([1, None, 2, None, 3]), 2) == 2
    print("All tests passed.")
