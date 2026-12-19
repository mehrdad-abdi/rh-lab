def remove_Occ(s, char):
    result = ""
    last_occurrence_index = -1
    for i, c in enumerate(s):
        if c == char:
            if last_occurrence_index == -1:
                last_occurrence_index = i
            else:
                continue
        result += c
    if last_occurrence_index != -1:
        result = result[:last_occurrence_index] + result[last_occurrence_index + 1:]
    return result
