def differ_At_One_Bit_Pos(x, y):
    # XOR operation between x and y will set all the bits that are different
    # If the result of XOR is not zero, it means the two numbers differ at one bit position
    return (x ^ y) != 0
