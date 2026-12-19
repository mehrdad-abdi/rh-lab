def is_Diff(num):
    # Calculate the difference between the number and its double
    difference = abs(num - 2 * num)
    
    # Check if the difference is divisible by 11
    return difference % 11 == 0
