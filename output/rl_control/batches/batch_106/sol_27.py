import math

def area_tetrahedron(side_length):
    """
    Calculate the surface area of a tetrahedron.
    
    Parameters:
    side_length (float): The length of the side of the tetrahedron.
    
    Returns:
    float: The surface area of the tetrahedron.
    """
    base_area = math.sqrt(3) / 4 * side_length ** 2
    height = math.sqrt(6) / 4 * side_length ** 2
    surface_area = 4 * base_area + 4 * height
    return surface_area

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(3, 15.588457268119894), (20, 692.8203230275509), (10, 173.20508075688772)]
    all_passed = True
    for side_length, expected in test_cases:
        result = area_tetrahedron(side_length)
        if not math.isclose(result, expected, rel_tol=1e-9):
            print(f"Test failed for side length {side_length}: expected {expected}, got {result}")
            all_passed = False
    if all_passed:
        print("All test cases passed!")

check_solution()
