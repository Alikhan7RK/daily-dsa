"""LeetCode #108 — Convert Sorted Array to Binary Search Tree (Easy)

Turn a sorted list into a height-balanced binary search tree.

Idea (middle element as the root):
    Make the middle element the root. Everything left of it is smaller and
    goes into the left subtree, everything right of it into the right subtree,
    and both halves have (almost) the same size. Build each half the same way.
    Passing index bounds instead of slicing avoids copying the list.

Complexity:
    Time  O(n) — one node per element.
    Space O(log n) — recursion depth of a balanced tree (plus the tree itself).
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def sorted_array_to_bst(nums: list[int]):
    def build(lo, hi):
        if lo > hi:
            return None
        mid = (lo + hi) // 2
        node = TreeNode(nums[mid])
        node.left = build(lo, mid - 1)
        node.right = build(mid + 1, hi)
        return node

    return build(0, len(nums) - 1)


def inorder(node):
    return inorder(node.left) + [node.val] + inorder(node.right) if node else []


def balanced_height(node):
    """Height of the tree, or -1 if some node's subtrees differ by more than 1."""
    if not node:
        return 0
    left, right = balanced_height(node.left), balanced_height(node.right)
    if left < 0 or right < 0 or abs(left - right) > 1:
        return -1
    return max(left, right) + 1


if __name__ == "__main__":
    for nums in ([-10, -3, 0, 5, 9], [1, 3], [7], [], list(range(15)), list(range(16))):
        root = sorted_array_to_bst(nums)
        assert inorder(root) == nums, nums  # a valid BST keeps the sorted order
        assert balanced_height(root) >= 0, nums  # and it is height-balanced
    assert balanced_height(sorted_array_to_bst(list(range(15)))) == 4  # perfect tree
    print("All tests passed.")
