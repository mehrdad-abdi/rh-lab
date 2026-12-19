from typing import Tuple, Optional

def find_solution(a: int, b: int, n: int) -> Optional[Tuple[int, int]]:
    for x in range(n // a + 1):
        if (n - a * x) % b == 0:
            y = (n - a * x) // b
            return (x, y)
    return None
