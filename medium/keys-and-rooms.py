# Idea: rooms are nodes and keys are edges. Search from room 0, entering every
# room whose key we pick up; all rooms can be visited if the search reaches all.
# Time: O(V + E), Space: O(V)


def can_visit_all_rooms(rooms: list[list[int]]) -> bool:
    seen = {0}
    stack = [0]
    while stack:
        room = stack.pop()
        for key in rooms[room]:
            if key not in seen:
                seen.add(key)
                stack.append(key)
    return len(seen) == len(rooms)


if __name__ == "__main__":
    assert can_visit_all_rooms([[1], [2], [3], []]) is True
    assert can_visit_all_rooms([[1, 3], [3, 0, 1], [2], [0]]) is False  # room 2 is locked
    assert can_visit_all_rooms([[]]) is True
    print("All tests passed.")
