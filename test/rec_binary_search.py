def binary_search(lst, value):
    lst = sorted(lst)
    if lst[0] is None:
        return -1
    else:
        max = len(lst) - 1
        min = 0
        result = help(lst, value, max, min)
    return result


def help(lst, value, max, min):
    mid = (min + max)//2

    if value > lst[mid]:
        min = mid
        if lst[mid+1] == value:
            return mid+1
        if max-mid == 1:
            return -1
        return help(lst, value, max, min)

    elif value < lst[mid]:
        max = mid
        return help(lst, value, max, min)

    elif lst[mid] == value:
        return mid


lst = [1, 2, 3, 5, 7, 9, 11]
print(binary_search(lst, 300))
