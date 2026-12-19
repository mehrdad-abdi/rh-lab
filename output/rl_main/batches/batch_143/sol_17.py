import re

def move_num(s):
    non_num = re.sub(r'\d+', '', s)  # Remove all digits from the string
    num = re.findall(r'\d+', s)  # Find all digits in the string
    return non_num + ''.join(num)  # Concatenate the non-digit part with the digit part
