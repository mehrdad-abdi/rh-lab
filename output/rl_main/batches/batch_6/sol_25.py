def extract_quotation(s):
    # Initialize an empty list to store the extracted values
    result = []
    # Use regular expression to find all occurrences of substrings between " and "
    matches = re.findall(r'"([^"]+)"', s)
    # Append the found substrings to the result list
    result.extend(matches)
    return result
