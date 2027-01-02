# Idea: add the lengths of the months before this one, with 29 days in
# February in leap years (divisible by 4, except centuries not divisible by 400).
# Time: O(1), Space: O(1)


def day_of_year(date: str) -> int:
    year, month, day = map(int, date.split("-"))
    leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
    months = [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return sum(months[:month - 1]) + day


if __name__ == "__main__":
    from datetime import date, timedelta

    assert day_of_year("2019-01-09") == 9
    assert day_of_year("2019-02-10") == 41
    assert day_of_year("2000-12-31") == 366  # 2000 is a leap year
    assert day_of_year("1900-03-01") == 60  # 1900 is not
    d = date(1900, 1, 1)
    while d.year < 2030:
        assert day_of_year(d.isoformat()) == d.timetuple().tm_yday, d
        d += timedelta(days=1)
    print("All tests passed.")
