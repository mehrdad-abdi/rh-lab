def index_multiplication(tuple1, tuple2):
    # Use list comprehension to iterate through each tuple and multiply corresponding elements
    result = tuple(tuple(a*b for a, b in zip(t1[i], t2[i])) for i in range(len(tuple1)))
    return result
