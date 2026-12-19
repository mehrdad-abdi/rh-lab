import re

def extract_quotation(text):
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, text)
    return matches

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [
        ('Cortex "A53" Based "multi" tasking "Processor"', ['A53', 'multi', 'Processor']),
        ('Cast your "favorite" entertainment "apps"', ['favorite', 'apps']),
        ('Watch content "4k Ultra HD" resolution with "HDR 10" Support', ['4k Ultra HD', 'HDR 10']),
        ("Watch content '4k Ultra HD' resolution with 'HDR 10' Support", []),
    ]
    
    for text, expected in test_cases:
        result = extract_quotation(text)
        assert result == expected, f"Failed for {text}. Expected {expected}, got {result}."
    print("All test cases passed successfully.")

# Run the check function to verify the solution
check_solution()
