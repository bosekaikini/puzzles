def get_puzzle20():
    import math
    factorial = math.factorial(100)

    return sum(int(digit) for digit in str(factorial))

