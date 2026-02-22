def get_puzzle25():
    a, b, index= 0, 1, 1

    while True:
        a, b = b, a + b
        index += 1
        if len(str(b)) >= 1000:
            return index