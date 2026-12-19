from itertools import groupby

def pack_consecutive_duplicates(lst):
    """
    Pack consecutive duplicates of elements in the list into sublists.
    
    Parameters:
    lst (list): The list of elements to be packed.
    
    Returns:
    list: A list of sublists, where each sublist contains consecutive duplicates.
    """
    return [list(group) for _, group in groupby(lst)]
