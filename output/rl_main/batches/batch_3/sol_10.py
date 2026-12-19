def max_sub_array_sum_repeated(arr, k, n):
    # Convert the array to a string to easily repeat it
    str_arr = ''.join(map(str, arr))
    
    # Create a new array by repeating the string k times
    repeated_arr = str_arr * k
    
    # Split the repeated array into individual numbers
    num_arr = repeated_arr.split()
    
    # Convert the list of strings to integers
    int_arr = [int(num) for num in num_arr]
    
    # Calculate the sum of the entire array
    total_sum = sum(int_arr)
    
    # Return the total sum as the result
    return total_sum
