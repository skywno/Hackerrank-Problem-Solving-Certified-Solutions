#!/bin/python3

import math
import os
import random
import re
import sys


#
# Complete the 'mostBalancedPartition' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER_ARRAY parent
#  2. INTEGER_ARRAY files_size
#

def mostBalancedPartition(parent, files_size):
    # Write your code here.
    # My first own code
    l = len(parent)
    total = sum(files_size)
    subtree_files_size = [0] * l
    for i in range(l-1, -1, -1):
        subtree_files_size[i] += files_size[i]
        j = parent[i]
        while j != -1:
            subtree_files_size[j] += files_size[i]
            j = parent[j]

    min_diff = 10**100
    for i in range(0,l):
        if parent[i] == -1:
            continue
        diff = abs(total - 2 * subtree_files_size[i])
        if diff < min_diff:
            min_diff = diff

    return min_diff


def mostBalancedPartition2(parent, files_size):
    # Write your code here.
    # My first own code
    l = len(parent)
    total = sum(files_size)

    subtree_files_size = files_size[:]
    for i in range(l-1, 0, -1):
        subtree_files_size[parent[i]] += subtree_files_size[i]

    min_diff = 10**100
    for i in range(0,l):
        if parent[i] == -1:
            continue
        diff = abs(total - 2 * subtree_files_size[i])
        if diff < min_diff:
            min_diff = diff

    return min_diff

def mostBalancedPartition3(parent, files_size):
    # Write your code here.
    # My first own code
    subtree = files_size[:]
    for i in range(len(parent)-1, 0, -1):
        subtree[parent[i]] += subtree[i]
    total = sum(files_size)
    return min(abs(total - 2 * subtree[i]) for i in range(0, len(parent)))


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    parent_count = int(input().strip())

    parent = []

    for _ in range(parent_count):
        parent_item = int(input().strip())
        parent.append(parent_item)

    files_size_count = int(input().strip())

    files_size = []

    for _ in range(files_size_count):
        files_size_item = int(input().strip())
        files_size.append(files_size_item)

    result = mostBalancedPartition2(parent, files_size)

    fptr.write(str(result) + '\n')

    fptr.close()
