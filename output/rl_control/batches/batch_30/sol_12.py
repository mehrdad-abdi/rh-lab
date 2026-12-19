def dog_age(human_age):
    # dog's first two years are 10.5 human years each
    # subsequent years are 4 human years each
    if human_age <= 2:
        return 10.5 * human_age
    else:
        return 10.5 * 2 + (human_age - 2) * 4
