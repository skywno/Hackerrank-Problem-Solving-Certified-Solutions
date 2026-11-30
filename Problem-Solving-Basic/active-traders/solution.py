#!/bin/python3

import math
import os
import random
import re
import sys
from collections import Counter, defaultdict
from typing import Dict

#
# Complete the 'mostActive' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts STRING_ARRAY customers as parameter.
#

def mostActive(customers):
    # Write your code here.
    # My own terrible code that works
    customers_count = len(customers)
    customers_dict: Dict[str,int] = {}
    for customer in customers:
        if customer not in customers_dict.keys():
            customers_dict[customer] = 1
        else:
            customers_dict[customer] = customers_dict[customer] + 1

    return sorted(list([c for c, f in customers_dict.items() if f >= 0.05 * customers_count]))


def most_active2(customers):
    """Names that make up at least 5% of the trades, in alphabetical order."""
    total = len(customers)
    counts = Counter(customers)
    return sorted(name for name, count in counts.items() if count / total >= 0.05)

def mostActive3(customers):
    d = defaultdict[str,int](int)
    for c in customers:
        d[c] += 1
    return sorted([c for c, cnt in d.items() if cnt / len(customers) >= 0.05])
    

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    customers_count = int(input().strip())

    customers = []

    for _ in range(customers_count):
        customers_item = input()
        customers.append(customers_item)

    result = mostActive3(customers)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
