def get_puzzle17():
    numbers = {
        1: 'one',
        2: 'two',
        3: 'three',
        4: 'four',
        5: 'five',
        6: 'six',
        7: 'seven',
        8: 'eight',
        9: 'nine',
        10: 'ten',
        11: 'eleven',
        12: 'twelve',
        13: 'thirteen',
        14: 'fourteen',
        15: 'fifteen',
        16: 'sixteen',
        17: 'seventeen',
        18: 'eighteen',
        19: 'nineteen',
        20: 'twenty',
        30: 'thirty',
        40: 'forty',
        50: 'fifty',
        60: 'sixty',
        70: 'seventy',
        80: 'eighty',
        90: 'ninety'
    }

    total_length = len('onethousand')

    for i in range(1,1000):
        if i in numbers:
            total_length += len(numbers[i])
        elif i <100:
            tens = (i //10) *10
            ones = i %10
            total_length += len(numbers[tens]) + len(numbers[ones])
        else:
            hundreds = i //100
            remainder = i %100
            total_length += len(numbers[hundreds]) + len('hundred')
            if remainder >0:
                total_length += len('and')
                if remainder in numbers:
                    total_length += len(numbers[remainder])
                else:
                    tens = (remainder //10) *10
                    ones = remainder %10
                    total_length += len(numbers[tens]) + len(numbers[ones])

    return total_length

print(get_puzzle17())