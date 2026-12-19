def index_multiplication(tuple1, tuple2):
    result = []
    for i in range(len(tuple1)):
        new_tuple = ()
        for j in range(len(tuple1[i])):
            new_tuple += (tuple1[i][j] * tuple2[i][j],)
        result.append(new_tuple)
    return tuple(result)
