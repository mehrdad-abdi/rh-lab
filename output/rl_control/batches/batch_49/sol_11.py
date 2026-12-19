def is_Diff(number):
    # Calculate the difference between the sum of digits at odd positions and the sum of digits at even positions
    sum_odd = sum(int(digit) for digit in str(number)[::2])
    sum_even = sum(int(digit) for digit in str(number)[1::2])
    
    # Return True if the difference is divisible by 11, False otherwise
    return sum_odd - sum_even % 11 == 0
