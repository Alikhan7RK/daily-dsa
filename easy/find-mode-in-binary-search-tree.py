# Idea: inorder visits a BST in sorted order, so equal values come in runs.
# Track the current run length and keep every value whose run ties the best.
# Time: O(n), Space: O(h) for the stack, besides the output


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


def find_mode(root) -> list[int]:
    modes, best = [], 0
    prev, run = None, 0
    stack, node = [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        run = run + 1 if node.val == prev else 1
        prev = node.val
        if run > best:
            modes, best = [node.val], run
        elif run == best:
            modes.append(node.val)
        node = node.right
    return modes


if __name__ == "__main__":
    assert find_mode(from_level([1, None, 2, 2])) == [2]
    assert find_mode(from_level([0])) == [0]
    assert find_mode(from_level([2, 1, 3])) == [1, 2, 3]  # all tie
    assert find_mode(from_level([5, 3, 7, 3, 5, None, 7])) == [3, 5, 7]
    print("All tests passed.")
