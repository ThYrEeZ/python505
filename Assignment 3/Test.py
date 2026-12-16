import math


def next_prime(n):
    if n <= 2:
        return 2
    else:
        while True:
            is_prime = True

            for i in range(2, int(math.sqrt(n)) + 1):
                if n % i == 0:
                    is_prime = False
                    break
            if is_prime:
                return n

            n += 1


print(next_prime(97))