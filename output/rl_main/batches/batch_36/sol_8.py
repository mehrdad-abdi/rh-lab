from collections import Counter

def tuple_intersection(list1, list2):
    # Count occurrences of each tuple in both lists
    count1 = Counter(tuple1)
    count2 = Counter(tuple2)
    
    # Find the common elements with their counts
    common_tuples = {k: min(count1[k], count2[k]) for k in count1 if k in count2}
    
    # Convert the common tuples back to tuples
    result = {tuple(k) for k, v in common_tuples.items()}
    
    return result
