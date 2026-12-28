# Idea: choose the four parts one at a time, each 1 to 3 digits, valid if it is
# 0..255 with no leading zero. Prune when the digits left cannot fill the parts.
# Time: O(1) (at most 3^4 ways for at most 12 digits), Space: O(1)


def restore_ip_addresses(s: str) -> list[str]:
    result = []

    def valid(part):
        return part == "0" or (part[0] != "0" and int(part) <= 255)

    def backtrack(start, parts):
        left = len(s) - start
        need = 4 - len(parts)
        if need == 0:
            if left == 0:
                result.append(".".join(parts))
            return
        if not need <= left <= 3 * need:
            return
        for size in (1, 2, 3):
            part = s[start:start + size]
            if len(part) == size and valid(part):
                backtrack(start + size, parts + [part])

    backtrack(0, [])
    return result


if __name__ == "__main__":
    assert sorted(restore_ip_addresses("25525511135")) == ["255.255.11.135", "255.255.111.35"]
    assert restore_ip_addresses("0000") == ["0.0.0.0"]
    assert sorted(restore_ip_addresses("101023")) == sorted(
        ["1.0.10.23", "1.0.102.3", "10.1.0.23", "10.10.2.3", "101.0.2.3"]
    )
    assert restore_ip_addresses("1111111111111") == []  # 13 digits is too long
    assert restore_ip_addresses("256256256256") == []
    print("All tests passed.")
