def move_num(s):
    """
    Move all the numbers to the end of the given string.

    Args:
    s (str): The input string containing letters and numbers.

    Returns:
    str: The modified string with numbers moved to the end.
    """
    # Extract numbers
    numbers = [char for char in s if char.isdigit()]
    # Extract letters
    letters = [char for char in s if not char.isdigit()]
    # Concatenate letters and numbers
    return ''.join(letters + numbers)
