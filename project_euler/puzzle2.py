def get_puzzle2():
    import numpy as np
    sum=0
    A=np.array([[1,1],[1,0]])
    fib_next=np.array([[1,1],[1,0]])

    fib_current=A @ fib_next
    n=3
    while fib_current[0][1]<4000000:
        if fib_current[0][1]%2==0:
            sum+=fib_current[0][1]
        fib_current=fib_current @ fib_next
    
    return sum