def is_Diff(number):
    # Calculate the sum of digits in the number
    sum_of_digits = 0
    while number > 0:
        sum_of_digits += number % 10
        number //= 10
    # Check if the sum of digits is divisible by 11
    return sum_of_digits % 11 == 0
