import re

def move_num(s):
    # Use regular expression to find all numbers in the string
    numbers = re.findall(r'\d+', s)
    # Use regular expression to find all letters in the string
    letters = re.findall(r'[a-zA-Z]+', s)
    # Join the letters back into a string
    result = ''.join(letters)
    # Join the numbers back into a string
    result += ''.join(numbers)
    return result
