# Idea: keep the valid scores on a stack: "+" pushes the sum of the top two,
# "D" doubles the top, "C" removes it, a number is pushed. Sum at the end.
# Time: O(n), Space: O(n)


def cal_points(operations: list[str]) -> int:
    scores = []
    for op in operations:
        if op == "+":
            scores.append(scores[-1] + scores[-2])
        elif op == "D":
            scores.append(2 * scores[-1])
        elif op == "C":
            scores.pop()
        else:
            scores.append(int(op))
    return sum(scores)


if __name__ == "__main__":
    assert cal_points(["5", "2", "C", "D", "+"]) == 30
    assert cal_points(["5", "-2", "4", "C", "D", "9", "+", "+"]) == 27
    assert cal_points(["1", "C"]) == 0
    assert cal_points(["-3"]) == -3
    print("All tests passed.")
