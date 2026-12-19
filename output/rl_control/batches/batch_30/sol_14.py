def dog_age(human_age):
    # First year of human life is equal to 15 dog years
    if human_age <= 1:
        return 15
    # Subsequent years are calculated at 4 dog years per year
    elif human_age <= 2:
        return 15 + (human_age - 1) * 4
    else:
        # After the first two years, the dog ages 4 dog years per year
        return 15 + 8 + (human_age - 2) * 4
