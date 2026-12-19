def odd_Equivalent(binary_string, rotation_count):
    result = 0
    for i in range(rotation_count):
        rotated_string = binary_string[-1] + binary_string[:-1]
        if int(rotated_string, 2) % 2 != 0:
            result += 1
    return result
