def sum_of_digits(lst):
    # Initialize the sum to 0
    total_sum = 0
    # Iterate over each element in the list
    for element in lst:
        # Convert the element to a string to iterate over each character
        for char in str(element):
            # Convert the character back to an integer and add to the total sum
            total_sum += int(char)
    # Return the total sum of digits
    return total_sum
