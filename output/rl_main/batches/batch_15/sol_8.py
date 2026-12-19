import re

def move_num(s):
    # Use regular expression to find all occurrences of numbers in the string
    nums = re.findall(r'\d+', s)
    # Filter out non-digit characters and convert to a list of integers
    digits = [int(num) for num in nums if num.isdigit()]
    # Remove all numbers from the string
    s = re.sub(r'\d+', '', s)
    # Append the sorted list of digits to the string
    return s + ''.join(map(str, digits))
