def move_num(s):
    # Extract all numbers from the string
    numbers = [char for char in s if char.isdigit()]
    
    # Filter out numbers from the string
    cleaned_s = ''.join(char for char in s if not char.isdigit())
    
    # Append the numbers to the end of the cleaned string
    result = cleaned_s + ''.join(numbers)
    
    return result
