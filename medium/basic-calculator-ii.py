# Idea: + and - push a signed term; * and / combine with the last term right
# away (higher precedence). The answer is the sum of the terms.
# Time: O(n), Space: O(n)


def calculate(s: str) -> int:
    terms = []
    number = 0
    op = "+"
    for i, ch in enumerate(s):
        if ch.isdigit():
            number = number * 10 + int(ch)
        if ch in "+-*/" or i == len(s) - 1:
            if op == "+":
                terms.append(number)
            elif op == "-":
                terms.append(-number)
            elif op == "*":
                terms.append(terms.pop() * number)
            else:
                terms.append(int(terms.pop() / number))
            op = ch
            number = 0
    return sum(terms)


if __name__ == "__main__":
    import random

    assert calculate("3+2*2") == 7
    assert calculate(" 3/2 ") == 1
    assert calculate(" 3+5 / 2 ") == 5
    assert calculate("14-3/2") == 13
    assert calculate("2-7/2") == -1  # -3.5 truncates to -3
    rng = random.Random(227)
    for _ in range(300):
        nums = [rng.randint(0, 20) for _ in range(rng.randint(1, 5))]
        ops = [rng.choice("+-*") for _ in nums[1:]]
        expr = str(nums[0]) + "".join(o + str(n) for o, n in zip(ops, nums[1:]))
        assert calculate(expr) == eval(expr), expr
    print("All tests passed.")
