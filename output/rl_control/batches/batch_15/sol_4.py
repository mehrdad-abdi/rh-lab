def extract_values(input_string):
    # Use regular expression to find all substrings between double quotes
    matches = re.findall(r'"([^"]*)"', input_string)
    return matches
