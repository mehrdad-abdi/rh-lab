import re

def extract_quotation(input_string):
    # Use regular expression to find all occurrences of text enclosed in double quotes
    matches = re.findall(r'"([^"]*)"', input_string)
    return matches

# Check function to verify the correctness of the solution
def check_solution():
    assert extract_quotation('Cortex "A53" Based "multi" tasking "Processor"') == ['A53', 'multi', 'Processor']
    assert extract_quotation('Cast your "favorite" entertainment "apps"') == ['favorite', 'apps']
    assert extract_quotation('Watch content "4k Ultra HD" resolution with "HDR 10" Support') == ['4k Ultra HD', 'HDR 10']
    assert extract_quotation("Watch content '4k Ultra HD' resolution with 'HDR 10' Support") == []
    print("All tests passed!")

# Run the check function
check_solution()
