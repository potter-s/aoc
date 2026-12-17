import math
import os
import sys

"""
FIXME: Credit the help on subreddit
"""

def cum_len(n):
    """
    Calculate cumulative length after n parts;
    length is seed + 1 + 2 + 3 ...
    i.e. seed + 1/2 (n)(n+1)
    """
    return len(seed) + int(0.5 * n * (n + 1))

def build_indices():
    """
    Array describing the parts of the password indicating
    the indices each part is copied from; use to track back
    to the seed
    Each element contains the position of the final element
    of the part and the index of the position it was copied from

    For a seed of length five you get
    [0, 4] seed final position 4 (first number is irrelevant)
    [5, 0] first character (pos 0) copied to pos 5
    [7, 1] characters starting at pos 1 (and going backwards) copied to pos 7
    [10, 2] characters starting at pos 2 copied to pos 10
    ...
    """
    indices = [[0, len(seed) - 1]]
    i = 0
    while True:
        last_element = cum_len(i + 1) - 1
        first_index = i
        indices.append([last_element, first_index])
        if last_element > pstart + plen:
            break
        i += 1
    return indices

def getchar(indices, n):
    """
    Recursive function to work back from an index to the original element.
    Printing out the maxn and indices arrays
    """
    if n in lookup:
        return lookup[n]
    if n < len(seed):
        return seed[n:n+1]
    i = 0
    # Find the part which includes the number we want
    while indices[i][0] < n:
        i += 1
    index = indices[i][0]
    val = getchar(indices, index + (indices[i][1] - n))
    lookup[n] = val
    return val

# Cache values to save recomputation
lookup = {}

if len(sys.argv) < 2:
    sys.exit(1)
fp = open(sys.argv[1], 'r')

for line in fp:
    if line.startswith("Seed"):
        seed = line.strip().split()[-1]
    if line.startswith("Password start"):
        pstart = int(line.strip().split()[-1]) - 1
    if line.startswith("Password length"):
        plen = int(line.strip().split()[-1])

indices = build_indices()

for i in range(pstart, pstart + plen):
    print(getchar(indices, i), end='')
print()
