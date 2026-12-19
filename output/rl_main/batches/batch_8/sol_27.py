def dog_age(human_age):
    """Calculate a dog's age in dog's years.

    Args:
    human_age (int): The age of the human.

    Returns:
    int: The age of the dog in dog's years.
    """
    # First year of dog's life is 10.5 human years
    # Each subsequent year of the dog's life is 4 human years
    if human_age <= 1:
        return human_age * 10.5
    else:
        return 10.5 + (human_age - 1) * 4
