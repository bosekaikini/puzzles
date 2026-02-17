def get_puzzle0():
    sum=0
    count=0
    i=0
    while count<251000:
        if i%2 !=0:
            sum+=i*i
            count+=1
        i+=1
    return sum

get_puzzle0()