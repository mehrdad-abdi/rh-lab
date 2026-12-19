def decimal_to_binary(n):
    return bin(n)[2:].zfill(4)  # Convert the number to binary, remove the '0b' prefix, and pad with zeros to ensure it is 4 digits long
