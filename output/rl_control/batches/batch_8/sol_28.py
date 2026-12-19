def dog_age(your_age):
    """Compute a dog's age in dog years based on human years.

    Args:
    your_age (int): The age of the dog in human years.

    Returns:
    int: The age of the dog in dog years.
    """
    if your_age <= 2:
        return your_age * 10.5
    elif your_age <= 5:
        return (your_age - 2) * 4 + 21
    else:
        return (your_age - 5) * 5 + 61
