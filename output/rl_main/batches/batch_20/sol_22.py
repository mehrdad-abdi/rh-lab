import re

def move_num(s):
    # Use regular expression to find all numbers in the string
    numbers = re.findall(r'\d+', s)
    # Filter out any leading zeros that appear before numbers
    numbers = [num for num in numbers if num != '0']
    # Split the string into parts: non-numeric, numeric, and remaining
    parts = re.split(r'(\d+)', s)
    # Join the non-numeric part with the numeric part
    result = ''.join(parts)
    # Append the filtered numbers to the result
    result += ''.join(numbers)
    return result
