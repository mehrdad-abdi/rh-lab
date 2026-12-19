def max_difference(tuple_list):
    difference = max(tuple[1] - tuple[0] for tuple in tuple_list)
    return difference
