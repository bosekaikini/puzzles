def get_puzzle10():
    bound=2000000
    sieve = [True]*bound
    sieve[0] = sieve[1] = False
    for i in range(2, int(bound**0.5) + 1):
        if sieve[i]:
            for j in range(i*i, bound, i):
                sieve[j] = False

    sum = 0
    for i in range(bound):
        if sieve[i]:
            sum+=i
    return sum

print(get_puzzle10())