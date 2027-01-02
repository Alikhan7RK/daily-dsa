# Idea: track the nesting depth. A "(" at depth 0 and a ")" that returns to
# depth 0 are the outer pair of a primitive part; keep every other bracket.
# Time: O(n), Space: O(n) for the result


def remove_outer_parentheses(s: str) -> str:
    out, depth = [], 0
    for ch in s:
        if ch == "(":
            if depth:
                out.append(ch)
            depth += 1
        else:
            depth -= 1
            if depth:
                out.append(ch)
    return "".join(out)


if __name__ == "__main__":
    assert remove_outer_parentheses("(()())(())") == "()()()"
    assert remove_outer_parentheses("(()())(())(()(()))") == "()()()()(())"
    assert remove_outer_parentheses("()()") == ""
    assert remove_outer_parentheses("") == ""
    print("All tests passed.")
