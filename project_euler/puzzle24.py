def get_puzzle24():
    import math
    digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    
    result = ""
    target=999999
    while digits:
        n = len(digits) - 1
        permutations_per_digit = math.factorial(n)
        
        index = target // permutations_per_digit
        
        selected_digit = digits.pop(index)
        result += str(selected_digit)
        
        target %= permutations_per_digit
        
    return result

print(get_puzzle24())