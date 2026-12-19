def extract_quotation(input_string):
    result = []
    in_quotes = False
    current_word = ""

    for char in input_string:
        if char == '"':
            if in_quotes:
                result.append(current_word)
                current_word = ""
                in_quotes = False
            else:
                in_quotes = True
        elif in_quotes:
            current_word += char

    if in_quotes:
        result.append(current_word)

    return result
