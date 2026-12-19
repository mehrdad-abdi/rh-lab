def index_multiplication(tup1, tup2):
    # Initialize an empty list to store the result
    result = []
    # Iterate through the tuples and perform index-wise multiplication
    for i in range(len(tup1)):
        # Calculate the product of corresponding elements and append to result
        result.append((tup1[i][0] * tup2[i][0], tup1[i][1] * tup2[i][1]))
    # Return the list of tuples as the result
    return result
