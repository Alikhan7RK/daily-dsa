"""LeetCode #617 — Merge Two Binary Trees (Easy)

Overlay two binary trees: where both have a node, the merged node holds the
sum; where only one has a node, use that node.

Idea (recursive overlay):
    If one of the two nodes is missing, the merged subtree is simply the other
    one (reused as it is). Otherwise make a node with the sum and merge the
    left children and the right children the same way.

Complexity:
    Time  O(min(m, n)) — only positions where both trees have nodes are
          visited.
    Space O(min(h1, h2)) — recursion depth.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def merge_trees(root1, root2):
    if not root1:
        return root2
    if not root2:
        return root1
    node = TreeNode(root1.val + root2.val)
    node.left = merge_trees(root1.left, root2.left)
    node.right = merge_trees(root1.right, root2.right)
    return node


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


def to_level(root):
    """Level-order list with trailing None values removed."""
    out, queue = [], [root]
    while queue:
        node = queue.pop(0)
        out.append(node.val if node else None)
        if node:
            queue += [node.left, node.right]
    while out and out[-1] is None:
        out.pop()
    return out


if __name__ == "__main__":
    a = from_level([1, 3, 2, 5])
    b = from_level([2, 1, 3, None, 4, None, 7])
    assert to_level(merge_trees(a, b)) == [3, 4, 5, 5, 4, None, 7]
    assert to_level(merge_trees(from_level([1]), from_level([1, 2]))) == [2, 2]
    assert merge_trees(None, None) is None
    assert to_level(merge_trees(None, from_level([5, 6]))) == [5, 6]
    print("All tests passed.")
