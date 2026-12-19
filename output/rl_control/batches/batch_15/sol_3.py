def extract_values(string):
    result = []
    start = 1
    while start < len(string):
        if string[start] == '"':
            end = start + 1
            while end < len(string) and string[end] != '"':
                end += 1
            result.append(string[start + 1:end])
            start = end + 1
        else:
            start += 1
    return result
