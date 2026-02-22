def get_puzzle14():
    cache = {1: 1}

    def get_length(n):
        if n in cache:
            return cache[n]
        
        if n % 2 == 0:
            length = 1 + get_length(n // 2)
        else:
            length = 1 + get_length(3 * n + 1)
        
        cache[n] = length
        return length

    max_length = 0
    start=0

    for i in range(1, 1000000):
        current_length = get_length(i)
        if current_length > max_length:
            max_length = current_length
            start = i

    return start

print(get_puzzle14())