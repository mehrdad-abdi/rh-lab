def dog_age(years):
    """
    Calculate a dog's age in dog's years.
    
    Parameters:
    years (int): The dog's age in human years.
    
    Returns:
    int: The dog's age in dog's years.
    """
    if years <= 2:
        return years * 10.5
    else:
        return 21 + (years - 2) * 4
