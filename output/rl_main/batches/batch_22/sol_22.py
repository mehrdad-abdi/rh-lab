def dog_age(human_age):
    if human_age < 0:
        return "Invalid age. Age must be non-negative."
    
    if human_age <= 2:
        return 10.5 * human_age
    else:
        return 21 + 4 * (human_age - 2)
