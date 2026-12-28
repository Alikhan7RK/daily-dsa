# Idea: split the path on "/" and keep a stack of directories: skip "" and ".",
# pop on "..", push any other name. Join the stack to get the canonical path.
# Time: O(n), Space: O(n)


def simplify_path(path: str) -> str:
    stack = []
    for part in path.split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            if stack:
                stack.pop()
        else:
            stack.append(part)
    return "/" + "/".join(stack)


if __name__ == "__main__":
    assert simplify_path("/home/") == "/home"
    assert simplify_path("/home//foo/") == "/home/foo"
    assert simplify_path("/home/user/Documents/../Pictures") == "/home/user/Pictures"
    assert simplify_path("/../") == "/"  # cannot go above the root
    assert simplify_path("/.../a/../b/c/../d/./") == "/.../b/d"  # "..." is a name
    print("All tests passed.")
