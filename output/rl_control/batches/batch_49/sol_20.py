def move_num(s):
    # Split the string into three parts: numbers, letters, and spaces
    numbers = [char for char in s if char.isdigit()]
    letters = [char for char in s if char.isalpha()]
    spaces = [char for char in s if char.isspace()]
    
    # Concatenate the letters, spaces, and numbers in the desired order
    result = ''.join(letters) + ''.join(spaces) + ''.join(numbers)
    return result
