def decimal_to_binary(decimal):
    binary = bin(decimal).replace('0b', '')
    return binary.zfill(8)
