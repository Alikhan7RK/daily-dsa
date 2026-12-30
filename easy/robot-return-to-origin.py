# Idea: the robot is back at the origin exactly when it moved up as often as
# down and left as often as right.
# Time: O(n), Space: O(1)


def judge_circle(moves: str) -> bool:
    return moves.count("U") == moves.count("D") and moves.count("L") == moves.count("R")


if __name__ == "__main__":
    assert judge_circle("UD") is True
    assert judge_circle("LL") is False
    assert judge_circle("") is True
    assert judge_circle("RRDDLLUU") is True
    assert judge_circle("UDL") is False
    print("All tests passed.")
