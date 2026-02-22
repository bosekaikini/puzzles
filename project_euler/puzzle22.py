def get_puzzle22():

    with open(r'C:\Users\Bose\Downloads\puzzle22.txt', 'r') as f:
        names = f.read().replace('"', '').split(',')
    
    names.sort()
    
    total_score = 0
    for index, name in enumerate(names):
        name_score = sum(ord(char) - ord('A') + 1 for char in name)
        total_score += name_score * (index + 1)
    
    return total_score

print(get_puzzle22())