 

#!/bin/python3

from typing import Any


import math
import os
import random
import re
import sys

# Complete the 'longestSubarray' function below.
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY arr as parameter.

def longestSubarray(arr):
    # Write your code here.
    # very first code written
    ls = 0
    for i in range(0, len(arr)):
        sub = []
        sub.append(arr[i])
        j = i + 1
        while j < len(arr):
            s = set(sub + [arr[j]])
            if len(s) <= 2 and abs(min(s) - max(s)) < 2:
                sub.append(arr[j])
                j += 1
            else:
                break
        if len(sub) > ls:
            ls = len(sub)
    return ls

def longestSubarray2(arr):
    for start in range(len(arr)):
        low = high = arr[start]
        for end in range(start, len(arr)):
            low = min(low, arr[end])
            high = max(high, arr[end])
            if high - low > 1:
                break
            best = max(best, end - start + 1)
    return best





if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    arr_count = int(input().strip())

    arr = []

    for _ in range(arr_count):
        arr_item = int(input().strip())
        arr.append(arr_item)

    result = longestSubarray(arr)

    fptr.write(str(result) + '\n')

    fptr.close()
