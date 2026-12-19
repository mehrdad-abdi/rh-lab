import re

def move_num(s: str) -> str:
    # Split the string into parts: numbers and non-numbers
    nums, non_nums = re.split(r'\d+', s)
    # Concatenate the non-numbers with the numbers
    result = non_nums + nums
    return result
