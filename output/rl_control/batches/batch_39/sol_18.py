def sum_of_digits(lst):
    # Initialize the sum to 0
    total_sum = 0
    # Iterate through each element in the list
    for num in lst:
        # Convert the number to a string to iterate through each digit
        for digit in str(abs(num)):
            # Convert each character back to an integer and add to the total sum
            total_sum += int(digit)
    return total_sum
