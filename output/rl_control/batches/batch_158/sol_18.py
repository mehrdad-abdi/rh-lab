def move_num(s):
    # Split the string into parts: non-numbers and numbers
    parts = re.split(r'\d+', s)
    # Join the non-numbers with numbers at the end
    result = ''.join(parts[::2]) + ''.join(parts[1::2])
    return result
