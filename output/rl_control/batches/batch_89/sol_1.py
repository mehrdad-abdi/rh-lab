import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron.

    Args:
    side_length (float): The length of a side of the tetrahedron.

    Returns:
    float: The area of the tetrahedron.
    """
    # The area of a tetrahedron can be calculated using the formula:
    # A = sqrt(3) * a^2 / 4
    area = math.sqrt(3) * side_length ** 2 / 4
    return area

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [
        (3, 15.588457268119894),
        (20, 692.8203230275509),
        (10, 173.20508075688772)
    ]
    
    for side_length, expected in test_cases:
        result = area_tetrahedron(side_length)
        assert math.isclose(result, expected, rel_tol=1e-9), f"Failed for side length: {side_length}"
    print("All test cases passed!")

# Run the check function to verify the solution
check_function()
