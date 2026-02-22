def get_puzzle23():
    
    def get_d(n):
        if n < 2: return 0
        total = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i*i != n:
                    total += n // i
        return total

    abundant = [i for i in range(1, 21824) if get_d(i) > i]
    is_sum = [False] * 28124

    for idx, a in enumerate(abundant):
        for b in abundant[idx:]:
            if a + b < 28124:
                is_sum[a + b] = True
            else:
                break

    total_sum = sum(i for i, is_sum in enumerate(is_sum) if not is_sum)

    return total_sum