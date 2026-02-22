def get_puzzle21():
    def get_d(n):
        if n < 2: return 0
        total = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i*i != n:
                    total += n // i
        return total

    d_values = [get_d(i) for i in range(10000)]
    total_sum = 0
    for a in range(1, 10000):
        b = d_values[a]
        if b < 10000 and a != b and d_values[b] == a:
            total_sum += a

    return total_sum
