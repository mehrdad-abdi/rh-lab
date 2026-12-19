def index_multiplication(tuple1, tuple2):
    result = []
    for i in range(len(tuple1)):
        result.append(tuple([tuple1[i][j] * tuple2[i][j] for j in range(len(tuple1[i]))]))
    return tuple(result)
