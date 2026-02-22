def count_divisors(n):
    if n == 1:
        return 1
    count = 1
    d = 2
    temp = n
    while d * d <= temp:
        if temp % d == 0:
            exponent = 0
            while temp % d == 0:
                exponent += 1
                temp //= d
            count *= (exponent + 1)
        d += 1
    if temp > 1:
        count *= 2 
    return count

def get_puzzle12():
    i = 1
    while True:
        current_triangular = i * (i + 1) // 2
        num_divisors = count_divisors(current_triangular)
        if num_divisors > 500:
            return (i) * (i + 1) // 2
        i += 1