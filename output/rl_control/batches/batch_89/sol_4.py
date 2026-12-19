import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron given the length of its side.
    
    Args:
    side_length (float): The length of the side of the tetrahedron.
    
    Returns:
    float: The area of the tetrahedron.
    """
    # Calculate the area of one triangular base
    base_area = math.sqrt(3) / 4 * side_length ** 2
    # Calculate the total surface area
    total_surface_area = 4 * base_area
    return total_surface_area

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(3, 15.588457268119894), (20, 692.8203230275509), (10, 173.20508075688772)]
    for side_length, expected in test_cases:
        result = area_tetrahedron(side_length)
        assert math.isclose(result, expected, rel_tol=1e-9), f"Failed for side length: {side_length}"
    print("All test cases passed!")

check_solution()
