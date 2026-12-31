# Idea: number nodes like a heap (children of p are 2p, 2p + 1); a level's width
# is last - first + 1. Rebase each level to its first position to stay small.
# Time: O(n), Space: O(w) for the widest level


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


def width_of_binary_tree(root) -> int:
    best = 0
    level = [(root, 0)] if root else []
    while level:
        best = max(best, level[-1][1] - level[0][1] + 1)
        base = level[0][1]
        nxt = []
        for node, pos in level:
            pos -= base
            if node.left:
                nxt.append((node.left, 2 * pos))
            if node.right:
                nxt.append((node.right, 2 * pos + 1))
        level = nxt
    return best


if __name__ == "__main__":
    assert width_of_binary_tree(from_level([1, 3, 2, 5, 3, None, 9])) == 4
    assert width_of_binary_tree(from_level([1, 3, 2, 5, None, None, 9, 6, None, 7])) == 7
    assert width_of_binary_tree(from_level([1, 3, 2, 5])) == 2
    assert width_of_binary_tree(None) == 0
    print("All tests passed.")
