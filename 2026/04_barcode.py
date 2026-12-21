import math
import sys


def unique(l):
    """
    Are all letters (exc ?) unique
    """
    unique_letters = set(l) - set('?')
    return len(unique_letters) < 2

def test(s, l):
    """
    Break string into l sized fragments and line up the characters
    at each position against one another and see if each position
    has more than one character type
    """
    fragments = []
    n_parts = math.ceil(len(s) / l)
    pos = l

    for i in range(n_parts):
        fragments.append(s[i * l: (i + 1) * l])

    # One element for each position
    pos_chars = []
    for i in range(len(fragments[0])):
        pos_chars.append([fragments[x][i] for x in range(len(fragments)) if i < len(fragments[x])])

    if all([unique(x) for x in pos_chars]):
        return True
    return False


if len(sys.argv) < 2:
    sys.exit(1)

total = 0
with open(sys.argv[1]) as fh:
    for line in fh:
        for i in range(1, len(line.strip()) + 1):
            if test(line.rstrip(), i):
                total += i
                break

print(total)
