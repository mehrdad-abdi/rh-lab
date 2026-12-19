def move_num(s):
    # Separate numbers and other characters
    num_chars = [char for char in s if char.isdigit()]
    other_chars = [char for char in s if not char.isdigit()]
    
    # Concatenate the numbers at the end
    return ''.join(other_chars + num_chars)
