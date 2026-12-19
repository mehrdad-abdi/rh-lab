def move_num(s):
    # Split the string into parts
    parts = s.split()
    # Separate numbers and letters
    numbers = [num for num in parts if num.isdigit()]
    letters = [char for char in parts if not char.isdigit()]
    # Combine the letters and numbers
    result = ''.join(letters + numbers)
    return result
