def sum_of_digits(lst):
    total_sum = 0
    for item in lst:
        if isinstance(item, int):  # Check if the item is an integer
            total_sum += sum(int(digit) for digit in str(item))  # Sum the digits of each integer
        elif isinstance(item, list):  # Check if the item is a list
            total_sum += sum_of_digits(item)  # Recursively sum the digits of the nested list
    return total_sum
