def get_puzzle5():
    import math
    n=20
    base_product=1
    for i in range(n,2,-1):
        if base_product%i != 0:
            divisor=math.gcd(i,base_product)
            base_product*=(i//divisor)
    return base_product