def move_num(s):
    # Extract all numbers from the string
    numbers = [char for char in s if char.isdigit()]
    
    # Remove numbers from the string
    s = ''.join([char for char in s if not char.isdigit()])
    
    # Append numbers to the end of the string
    return s + ''.join(numbers)
