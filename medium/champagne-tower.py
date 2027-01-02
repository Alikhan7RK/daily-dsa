# Idea: pour everything into the top glass and go down row by row: a glass
# holding more than 1 cup keeps 1 and splits the rest between the two below.
# Time: O(r^2) for the queried row r, Space: O(r)


def champagne_tower(poured: int, query_row: int, query_glass: int) -> float:
    row = [float(poured)]
    for _ in range(query_row):
        nxt = [0.0] * (len(row) + 1)
        for i, amount in enumerate(row):
            extra = max(0.0, amount - 1) / 2
            nxt[i] += extra
            nxt[i + 1] += extra
        row = nxt
    return min(1.0, row[query_glass])


if __name__ == "__main__":
    assert champagne_tower(1, 1, 1) == 0.0
    assert champagne_tower(2, 1, 1) == 0.5
    assert champagne_tower(100000009, 33, 17) == 1.0
    assert champagne_tower(4, 2, 1) == 0.5  # middle of row 2 gets two quarters
    assert champagne_tower(0, 0, 0) == 0.0
    print("All tests passed.")
