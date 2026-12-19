import math

def area_tetrahedron(side_length):
    """
    Calculate the surface area of a tetrahedron.
    
    :param side_length: The length of a side of the tetrahedron.
    :return: The surface area of the tetrahedron.
    """
    # Calculate the area of one equilateral triangle base
    base_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # There are 4 equilateral triangle bases in a tetrahedron
    total_surface_area = 4 * base_area
    return total_surface_area

# Check function with provided data points
def check_solution():
    test_cases = [(3, 15.588457268119894), (20, 692.8203230275509), (10, 173.20508075688772)]
    for side_length, expected in test_cases:
        result = area_tetrahedron(side_length)
        assert math.isclose(result, expected, rel_tol=1e-9), f"Failed for side length {side_length}. Expected {expected}, got {result}."
    print("All test cases passed.")

check_solution()
