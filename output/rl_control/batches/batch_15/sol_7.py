def extract_values(input_string):
    values = []
    start = input_string.find('"')  # Find the first occurrence of '"'
    while start != -1:
        end = input_string.find('"', start + 1)  # Find the next occurrence of '"'
        if end != -1:
            value = input_string[start + 1:end]  # Extract the value between quotation marks
            values.append(value)  # Add the extracted value to the list
            start = end  # Move to the next occurrence
        else:
            break  # Stop if no more quotation marks are found
    return values
