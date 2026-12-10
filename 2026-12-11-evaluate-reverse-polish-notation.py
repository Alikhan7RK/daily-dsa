"""LeetCode #150 — Evaluate Reverse Polish Notation (Medium)

Evaluate an arithmetic expression in postfix form, given as a list of tokens
(integers and + - * /). Division truncates toward zero.

Idea (stack):
    Read tokens left to right. Numbers go onto a stack; an operator pops the
    top two numbers (the second popped is the left operand), applies itself,
    and pushes the result. At the end the single remaining number is the
    answer.

Complexity:
    Time  O(n) — each token is handled once.
    Space O(n) — the stack of pending operands.
"""


def eval_rpn(tokens: list[str]) -> int:
    stack = []
    for tok in tokens:
        if tok in ("+", "-", "*", "/"):
            b = stack.pop()
            a = stack.pop()
            if tok == "+":
                stack.append(a + b)
            elif tok == "-":
                stack.append(a - b)
            elif tok == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))  # truncate toward zero, not floor
        else:
            stack.append(int(tok))
    return stack[0]


if __name__ == "__main__":
    assert eval_rpn(["2", "1", "+", "3", "*"]) == 9
    assert eval_rpn(["4", "13", "5", "/", "+"]) == 6
    assert eval_rpn(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22
    assert eval_rpn(["42"]) == 42
    assert eval_rpn(["-7", "2", "/"]) == -3
    print("All tests passed.")
