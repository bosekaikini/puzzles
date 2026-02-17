def get_puzzle3():
    import math
    factors=[]
    n=math.ceil(math.sqrt(600851475143))   
    k=600851475143
    for i in range(3,n):
        if k%i==0:
            factors.append(i)
            k = k // i
        i+=2
    
    if len(factors)==0:
        output=600851475143
    else:
        output=factors[-1]
    return output
