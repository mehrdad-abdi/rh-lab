def move_num(s):
    import re
    # Extract all numbers from the string using regex
    nums = re.findall(r'\d+', s)
    # Remove all numbers from the string
    s = re.sub(r'\d+', '', s)
    # Append the extracted numbers to the end of the string
    return s + ''.join(nums)
