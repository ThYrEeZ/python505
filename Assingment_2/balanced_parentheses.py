from stack import Stack


def checker(data):
    s = Stack()
    openers = "([{"
    closer = ")]}"
    for c in data:
        if c in openers:
            s.push(c)
        elif c in closer:
            if s.is_empty():
                return False
            top = s.pop()
            if top == "(" and c != ")":
                return False
            elif top == "{" and c != "}":
                return False
            elif top == "[" and c != "]":
                return False
    return (s.is_empty())


print(checker("{[]}"))    # True
print(checker("{[}"))     # False
print(checker("((("))     # False
print(checker("())"))     # False
print(checker("({[]})"))  # True
print(checker(""))        # True
