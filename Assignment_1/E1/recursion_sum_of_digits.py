def sum_of_digits(value):
    if value <= 0:
        return 0
    else:
        result = value % 10
    return result + sum_of_digits(value // 10)


print(sum_of_digits(1234))
