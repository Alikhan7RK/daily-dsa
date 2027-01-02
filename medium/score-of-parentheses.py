# Idea: only the innermost "()" pairs add points: each is worth 2^depth, where
# depth counts the pairs around it. Track the depth and add at each "()".
# Time: O(n), Space: O(1)


def score_of_parentheses(s: str) -> int:
    score = depth = 0
    for i, ch in enumerate(s):
        if ch == "(":
            depth += 1
        else:
            depth -= 1
            if s[i - 1] == "(":
                score += 1 << depth
    return score


def recursive(s):
    if not s:
        return 0
    depth = 0
    for i, ch in enumerate(s):
        depth += 1 if ch == "(" else -1
        if depth == 0:
            inner = 1 if i == 1 else 2 * recursive(s[1:i])
            return inner + recursive(s[i + 1:])
    return 0


if __name__ == "__main__":
    assert score_of_parentheses("()") == 1
    assert score_of_parentheses("(())") == 2
    assert score_of_parentheses("()()") == 2
    assert score_of_parentheses("(()(()))") == 6
    for s in ("((()))()", "(()())(())", "((())())", "()(()(()()))"):
        assert score_of_parentheses(s) == recursive(s), s
    print("All tests passed.")
