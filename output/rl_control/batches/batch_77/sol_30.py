def dog_age(years):
    # Dog's age in human years
    human_years = years * 10.5
    
    # Adjust for the first two years
    if years <= 2:
        return human_years
    else:
        # Calculate the age in dog years after the first two years
        dog_years = 2 * 10.5 + (years - 2) * 4
        return dog_years
