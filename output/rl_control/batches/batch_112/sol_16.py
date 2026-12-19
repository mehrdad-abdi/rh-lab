import math

def area_tetrahedron(side):
    """
    Calculate the area of a tetrahedron with a given side length.

    Args:
    side (float): The length of the side of the tetrahedron.

    Returns:
    float: The area of the tetrahedron.
    """
    base_area = (math.sqrt(3) / 4) * (side ** 2)
    height = math.sqrt(6) * (side ** 2) / 4
    return base_area * height

# Check function with provided data points
def check_solution():
    test_cases = [(3, 15.588457268119894), (20, 692.8203230275509), (10, 173.20508075688772)]
    for side, expected in test_cases:
        result = area_tetrahedron(side)
        assert math.isclose(result, expected, rel_tol=1e-9), f"Failed for side={side}. Expected {expected}, got {result}."
    print("All test cases passed successfully.")

check_solution()
