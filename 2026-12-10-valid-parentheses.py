"""LeetCode #20 — Valid Parentheses (Easy)

Given a string containing only '(', ')', '{', '}', '[' and ']', decide whether
every bracket is closed by the same type of bracket, in the correct order.

Idea (stack):
    Walk the string left to right. Push every opening bracket onto a stack.
    On a closing bracket, the most recent unmatched opener must be its pair:
    if the stack is empty or its top doesn't match, the string is invalid.
    Otherwise pop it. At the end the string is valid only if the stack is
    empty (no opener left unclosed).

    The stack works because brackets nest: the last one opened is always the
    first one that must be closed (LIFO).

Complexity:
    Time  O(n) — each character is pushed and popped at most once.
    Space O(n) — worst case, e.g. "((((((", all characters sit on the stack.
"""


def is_valid(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)
    return not stack


if __name__ == "__main__":
    assert is_valid("()[]{}")
    assert is_valid("{[()]}")
    assert not is_valid("(]")
    assert not is_valid("([)]")
    assert not is_valid("((")
    print("All tests passed.")
