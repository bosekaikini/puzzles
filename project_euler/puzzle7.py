def get_puzzle7():
    prime_count=1
    num=2
    while prime_count<10002:
        prime_count+=1
        i=2
        while True:
            if i*i>num:
                break
            if num%i==0:
                prime_count-=1
                break
            i+=1
        num+=1

    return num-1
