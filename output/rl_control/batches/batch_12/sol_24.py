def extract_quotation(s):
    # Split the string by quotation marks
    split_str = s.split('"')
    # Filter out the empty strings that result from splitting at the same character
    result = [s for s in split_str if s]
    return result
