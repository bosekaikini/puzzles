def get_puzzle6():
    sum_of_squares=0
    square_of_sum=0
    for i in range(1,101):
        sum_of_squares+=i*i
        square_of_sum+=i
        
    return square_of_sum*square_of_sum-sum_of_squares
