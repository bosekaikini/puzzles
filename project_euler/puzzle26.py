def get_puzzle26():
    max,choice=0,0
    for d in range(1,1000):
        remainders = {}
        value = 1
        position = 0

        while value != 0 and value not in remainders:
            remainders[value] = position
            value = (value * 10) % d
            position += 1

        if value != 0:
            cycle_length = position - remainders[value]
            if cycle_length > max:
                max = cycle_length
                choice = d

    return choice