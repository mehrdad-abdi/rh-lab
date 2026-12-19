def dog_age(human_age):
    """Calculate a dog's age in dog's years.

    Args:
    human_age (int): The age of the human.

    Returns:
    int: The age of the dog in dog's years.
    """
    # First 2 years of a dog's life are equivalent to 14 human years
    dog_years = human_age if human_age <= 2 else human_age - 2 + 14
    return dog_years
