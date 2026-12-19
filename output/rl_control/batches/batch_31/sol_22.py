def odd_Equivalent(binary_string, rotations):
    count = 0
    # If the string is empty or has a single character, there are no rotations to consider
    if len(binary_string) <= 1:
        return count
    # If the string is "1", there are 2 possible rotations that result in odd values
    elif binary_string == "1":
        return 2
    # For other cases, we need to count the number of rotations that result in odd values
    else:
        # Generate all possible rotations of the string
        for i in range(len(binary_string)):
            # Rotate the string by one position to the left
            rotated_string = binary_string[i:] + binary_string[:i]
            # Check if the rotated string has an odd value
            if int(rotated_string, 2) % 2 != 0:
                count += 1
        return count
