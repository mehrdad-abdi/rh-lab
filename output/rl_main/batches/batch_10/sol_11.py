def dog_age(human_years):
    # The first 2 years of a dog's life are equivalent to 10.5 human years each
    # After that, each year after the first 2 is equivalent to 4 human years
    return (human_years if human_years <= 2 else 21 + (human_years - 2) * 4)
