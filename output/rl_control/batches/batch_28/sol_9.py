def and_tuples(tuple1, tuple2):
    # Initialize a tuple to store the results
    result = ()
    
    # Loop through the elements of both tuples simultaneously
    for i in range(len(tuple1)):
        # Perform element-wise AND operation and tuple concatenation
        result += (tuple1[i] & tuple2[i],)
    
    return result
