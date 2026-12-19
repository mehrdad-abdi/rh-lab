def index_multiplication(tuple1, tuple2):
    # Using list comprehension to perform index wise multiplication
    result = tuple(tuple(a * b for a, b in zip(sub_tuple1, sub_tuple2)) for sub_tuple1, sub_tuple2 in zip(tuple1, tuple2))
    return result
