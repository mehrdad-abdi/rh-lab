def dog_age(years):
    # The first two years of a dog's life are considered 10.5 years each.
    # After that, each year is equivalent to 4.5 years.
    return years * 10.5 + (years - 2) * 4.5
