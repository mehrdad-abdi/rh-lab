def dog_age(young_years):
    # Assuming a dog's age in human years is 7 years for every 5 human years.
    if young_years >= 0:
        return 7 * young_years
    else:
        return "Invalid input. Age cannot be negative."
