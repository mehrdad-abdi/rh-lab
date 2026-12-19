def pack_consecutive_duplicates(lst):
    return [lst[i:i+len(set(lst[i]))] for i in range(len(lst))]
