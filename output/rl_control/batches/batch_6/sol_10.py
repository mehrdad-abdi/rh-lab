def decimal_to_binary(n):
    if n == 0:
        return '0'
    else:
        return bin(n).replace('0b', '')
