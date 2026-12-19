def sum_of_digits(nums):
    # Initialize the sum to 0
    total_sum = 0
    # Iterate through each element in the list
    for num in nums:
        # If the element is an integer, convert it to a string to iterate over each digit
        if isinstance(num, int):
            for digit in str(num):
                # Convert each digit back to an integer and add it to the total sum
                total_sum += int(digit)
        # If the element is a list, recursively call the sum_of_digits function on it
        elif isinstance(num, list):
            total_sum += sum_of_digits(num)
    # Return the total sum of digits
    return total_sum
