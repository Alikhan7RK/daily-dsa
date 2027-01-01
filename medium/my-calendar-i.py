# Idea: keep the bookings sorted by start. A new [start, end) fits if it ends
# before the next booking starts and starts after the previous one ends.
# Time: O(log n) search plus O(n) list insert, Space: O(n)

from bisect import bisect_left


class MyCalendar:
    def __init__(self):
        self.starts, self.ends = [], []

    def book(self, start: int, end: int) -> bool:
        i = bisect_left(self.starts, start)
        if i < len(self.starts) and self.starts[i] < end:
            return False
        if i > 0 and self.ends[i - 1] > start:
            return False
        self.starts.insert(i, start)
        self.ends.insert(i, end)
        return True


if __name__ == "__main__":
    import random

    cal = MyCalendar()
    assert cal.book(10, 20) is True
    assert cal.book(15, 25) is False
    assert cal.book(20, 30) is True  # touching is fine
    rng = random.Random(729)
    cal, booked = MyCalendar(), []
    for _ in range(500):
        s = rng.randint(0, 100)
        e = s + rng.randint(1, 10)
        expected = all(e <= a or s >= b for a, b in booked)
        assert cal.book(s, e) == expected, (s, e)
        if expected:
            booked.append((s, e))
    print("All tests passed.")
