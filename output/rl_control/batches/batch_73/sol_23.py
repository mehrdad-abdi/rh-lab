import re

def move_num(input_string):
    # Use regular expression to find all numbers in the string
    numbers = re.findall(r'\d+', input_string)
    # Remove all numbers from the string
    cleaned_string = re.sub(r'\d+', '', input_string)
    # Append all numbers to the end of the string
    result_string = cleaned_string + ''.join(numbers)
    return result_string
