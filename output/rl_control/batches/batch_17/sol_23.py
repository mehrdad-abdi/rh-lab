def is_Diff(n):
    # Calculate the difference between the sum of odd and even digits
    odd_sum = sum(int(digit) for digit in str(n) if int(digit) % 2 != 0)
    even_sum = sum(int(digit) for digit in str(n) if int(digit) % 2 == 0)
    
    # Check if the difference is divisible by 11
    return odd_sum % 11 == 0 or even_sum % 11 == 0
