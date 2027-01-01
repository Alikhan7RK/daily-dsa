# Idea: emails listed in the same account belong together, so union each email
# with the account's first one. Group emails by their root and sort each group.
# Time: O(E log E) for E emails (sorting), Space: O(E)

from collections import defaultdict


def accounts_merge(accounts: list[list[str]]) -> list[list[str]]:
    parent, owner = {}, {}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for name, *emails in accounts:
        for email in emails:
            parent.setdefault(email, email)
            owner[email] = name
            parent[find(email)] = find(emails[0])
    groups = defaultdict(list)
    for email in parent:
        groups[find(email)].append(email)
    return [[owner[root]] + sorted(emails) for root, emails in groups.items()]


if __name__ == "__main__":
    accounts = [
        ["John", "johnsmith@mail.com", "john_newyork@mail.com"],
        ["John", "johnsmith@mail.com", "john00@mail.com"],
        ["Mary", "mary@mail.com"],
        ["John", "johnnybravo@mail.com"],
    ]
    assert sorted(accounts_merge(accounts)) == sorted([
        ["John", "john00@mail.com", "john_newyork@mail.com", "johnsmith@mail.com"],
        ["Mary", "mary@mail.com"],
        ["John", "johnnybravo@mail.com"],
    ])
    chain = [["A", "a@x", "b@x"], ["A", "c@x"], ["A", "c@x", "b@x"]]
    assert accounts_merge(chain) == [["A", "a@x", "b@x", "c@x"]]  # merged through b and c
    print("All tests passed.")
