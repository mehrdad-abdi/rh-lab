def dog_age(years):
    """
    Calculates a dog's age in dog's years.
    
    Parameters:
    years (int): The dog's age in human years.
    
    Returns:
    int: The dog's age in dog's years.
    """
    if years < 2:
        return years * 10
    else:
        return 20 + (years - 2) * 4
