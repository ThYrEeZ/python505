def count(s, c):
    if len(s) <= 0:
        return 0
    if s[0] == c:
        return 1 + count(s[1:], c)
    return count(s[1:], c)


print(count("hello", "l"))
