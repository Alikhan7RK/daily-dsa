"""LeetCode #22 — Generate Parentheses (Medium)

Return every well-formed string made of n pairs of round brackets.

Idea (backtracking over valid prefixes):
    Build the string one character at a time. An opening bracket is allowed
    while fewer than n have been used, and a closing bracket is allowed only
    while some opening bracket is still unmatched. Under these two rules every
    prefix can be completed, so no invalid string is ever built.

Complexity:
    Time  O(n * C(n)) — C(n) = nth Catalan number, the count of results, each
          of length 2n.
    Space O(n) — recursion depth and current path, not counting the output.
"""


def generate_parenthesis(n: int) -> list[str]:
    result = []
    path = []

    def build(opened: int, closed: int) -> None:
        if closed == n:
            result.append("".join(path))
            return
        if opened < n:
            path.append("(")
            build(opened + 1, closed)
            path.pop()
        if closed < opened:
            path.append(")")
            build(opened, closed + 1)
            path.pop()

    build(0, 0)
    return result


if __name__ == "__main__":
    assert generate_parenthesis(1) == ["()"]
    assert sorted(generate_parenthesis(2)) == ["(())", "()()"]
    assert sorted(generate_parenthesis(3)) == [
        "((()))", "(()())", "(())()", "()(())", "()()()"
    ]
    eight = generate_parenthesis(8)
    assert len(eight) == len(set(eight)) == 1430  # 8th Catalan number, no repeats
    assert generate_parenthesis(0) == [""]
    print("All tests passed.")
