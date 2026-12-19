def move_num(s):
    num_positions = [i for i, char in enumerate(s) if char.isdigit()]
    num_chars = [char for char in s if char.isdigit()]
    non_num_chars = [char for char in s if not char.isdigit()]
    
    # Move all numbers to the end
    result = non_num_chars + num_chars
    
    return ''.join(result)
