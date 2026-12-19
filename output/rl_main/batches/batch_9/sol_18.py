def index_multiplication(tuple1, tuple2):
    # Iterate over the length of the tuples
    for i in range(len(tuple1)):
        # Multiply corresponding elements of the two tuples
        tuple1[i] = (tuple1[i][0] * tuple2[i][0], tuple1[i][1] * tuple2[i][1])
    return tuple1
