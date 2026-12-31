# Idea: convert times to minutes and sort them; the closest pair is two
# neighbours, or the last and first across midnight (first + 1440 - last).
# Time: O(n log n), Space: O(n)


def find_min_difference(time_points: list[str]) -> int:
    minutes = sorted(int(t[:2]) * 60 + int(t[3:]) for t in time_points)
    gaps = [b - a for a, b in zip(minutes, minutes[1:])]
    return min(gaps + [minutes[0] + 1440 - minutes[-1]])


if __name__ == "__main__":
    import random

    assert find_min_difference(["23:59", "00:00"]) == 1  # across midnight
    assert find_min_difference(["00:00", "23:59", "00:00"]) == 0
    assert find_min_difference(["01:00", "13:00"]) == 720
    rng = random.Random(539)
    for _ in range(300):
        mins = [rng.randint(0, 1439) for _ in range(rng.randint(2, 6))]
        times = [f"{m // 60:02d}:{m % 60:02d}" for m in mins]
        expected = min(
            min(abs(a - b), 1440 - abs(a - b))
            for i, a in enumerate(mins) for b in mins[i + 1:]
        )
        assert find_min_difference(times) == expected, times
    print("All tests passed.")
