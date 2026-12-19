from collections import Counter

def tuple_intersection(tuples1, tuples2):
    # Combine both lists of tuples into one
    combined_tuples = tuples1 + tuples2
    # Count the occurrences of each tuple
    count = Counter(combined_tuples)
    # Filter out tuples that appear more than once (duplicates)
    result = {tuple: count[tuple] for tuple in count if count[tuple] > 1}
    return result
