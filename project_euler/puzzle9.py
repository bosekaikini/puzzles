def get_puzzle9():
    for a in range(1, 334):
        for b in range(a+1, 500):
            c = 1000-a-b
            if a**2 + b**2 == c**2:
                return a*b*c

print(get_puzzle9())