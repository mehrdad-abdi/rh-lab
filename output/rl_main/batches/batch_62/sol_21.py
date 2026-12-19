from typing import *
from collections import *
from functools import *

def extract_index_list(l1: List[int], l2: List[int], l3: List[int]) -> List[int]:
    result = []
    for i in range(len(l1)):
        if l1[i] == l2[i] == l3[i]:
            result.append(l1[i])
    return result
