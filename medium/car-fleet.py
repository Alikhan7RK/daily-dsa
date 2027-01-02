# Idea: sort cars by position, nearest to the target first. A car catches the
# fleet ahead when its arrival time is not later; otherwise it starts a fleet.
# Time: O(n log n), Space: O(n)


def car_fleet(target: int, position: list[int], speed: list[int]) -> int:
    fleets, slowest = 0, 0.0
    for p, s in sorted(zip(position, speed), reverse=True):
        time = (target - p) / s
        if time > slowest:
            fleets += 1
            slowest = time
    return fleets


if __name__ == "__main__":
    assert car_fleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]) == 3
    assert car_fleet(10, [3], [3]) == 1
    assert car_fleet(100, [0, 2, 4], [4, 2, 1]) == 1  # all catch up
    assert car_fleet(10, [6, 8], [3, 2]) == 2
    print("All tests passed.")
