import re
def move_num(s):
    # Use regex to find all numeric characters and their positions
    nums = [(m.start(), m.group()) for m in re.finditer(r'\d', s)]
    # Remove all numeric characters from the string
    s = re.sub(r'\d', '', s)
    # Insert the numeric characters back into their original positions
    for pos, num in nums:
        s = s[:pos] + num + s[pos:]
    return s
