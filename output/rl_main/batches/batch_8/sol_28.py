def dog_age(your_age):
    # The first two years of a dog's life are counted as 10 years.
    # Every year after that is 4 years.
    if your_age <= 2:
        return your_age * 10
    else:
        return 20 + (your_age - 2) * 4
