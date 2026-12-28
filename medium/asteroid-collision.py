# Idea: keep survivors on a stack. A left-moving asteroid collides with
# right-moving ones on top: smaller ones explode, equal ones both explode.
# Time: O(n), Space: O(n)


def asteroid_collision(asteroids: list[int]) -> list[int]:
    stack = []
    for a in asteroids:
        alive = True
        while alive and a < 0 and stack and stack[-1] > 0:
            if stack[-1] < -a:
                stack.pop()
                continue
            if stack[-1] == -a:
                stack.pop()
            alive = False
        if alive:
            stack.append(a)
    return stack


if __name__ == "__main__":
    assert asteroid_collision([5, 10, -5]) == [5, 10]
    assert asteroid_collision([8, -8]) == []
    assert asteroid_collision([10, 2, -5]) == [10]
    assert asteroid_collision([-2, -1, 1, 2]) == [-2, -1, 1, 2]  # moving apart
    assert asteroid_collision([1, -2, -2, -2]) == [-2, -2, -2]
    print("All tests passed.")
