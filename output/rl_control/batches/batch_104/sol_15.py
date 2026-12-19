def dog_age(human_years):
    """
    Calculate a dog's age in dog's years.
    
    Parameters:
    human_years (int): The age of the dog in human years.
    
    Returns:
    int: The age of the dog in dog's years.
    """
    if human_years <= 2:
        return human_years * 10.5
    else:
        return 21 + (human_years - 2) * 4

# Check function with provided data points
assert dog_age(12) == 61
assert dog_age(15) == 73
assert dog_age(24) == 109
