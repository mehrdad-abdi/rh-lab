import re

def move_num(input_string):
    # Use regex to find all digits in the input string
    digits = re.findall(r'\d+', input_string)
    # Remove digits from the input string
    no_digits = re.sub(r'\d+', '', input_string)
    # Append all digits at the end of the string
    return no_digits + ''.join(digits)
