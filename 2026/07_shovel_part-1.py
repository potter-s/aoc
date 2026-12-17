import re
import sys

instr_between = {}
instr_relative = {}
pos = {}
shovel = None
all_points = set()
ref_points = set()

re_pos = re.compile("(\\w+) is at (\\d+),(\\d+)")
re_rel = re.compile("(\\w+) is ([+-]\\d+),([+-]\\d+) from (\\w+)")
re_between = re.compile("(\\w+) is between (\\w+) and (\\w+)")

if len(sys.argv) < 2:
    sys.exit(1)
fp = open(sys.argv[1], 'r')

for line in fp:
    l = line.strip()
    if 'is at' in l:
        m = re.match(re_pos, l)
        if not m:
            raise RuntimeError(f"Regex fail {l}")
        pos[m.group(1)] = [int(m.group(2)), int(m.group(3))]
        all_points.add(m.group(1))
    elif 'between' in l:
        m = re.match(re_between, l)
        if not m:
            raise RuntimeError(f"Regex fail {l}")
        instr_between[m.group(1)] = [m.group(2), m.group(3)]
        all_points.add(m.group(1))
        ref_points.add(m.group(2))
        ref_points.add(m.group(3))
    elif 'from' in l:
        m = re.match(re_rel, l)
        if not m:
            raise RuntimeError(f"Regex fail {l}")
        instr_relative[m.group(1)] = [m.group(4), int(m.group(2)), int(m.group(3))]
        all_points.add(m.group(1))
        ref_points.add(m.group(4))
    else:
        raise RuntimeError("Unexpected instruction")

orphans = ref_points - all_points
all_new = set()
for p in all_points:
    if not p in orphans:
        all_new.add(p) 
all_points = all_new

while len(pos.keys()) != len(all_points):
    if 'SHOVEL' in pos:
        break
    test_points = instr_relative.keys()
    fix_keys = test_points - pos.keys()
    for k in fix_keys:
        pt, x, y = instr_relative[k]
        if not pt in pos:
            continue
        pos[k] = []
        pos[k].append(x + pos[pt][0])
        pos[k].append(y + pos[pt][1])
    test_points = instr_between.keys()
    fix_keys = test_points - pos.keys()
    for k in fix_keys:
        rel1, rel2 = instr_between[k]
        if not (rel1 in pos and rel2 in pos):
            continue
        pos[k] = []
        pos[k].append(round((pos[rel1][0] + pos[rel2][0]) / 2))
        pos[k].append(round((pos[rel1][1] + pos[rel2][1]) / 2))

print(','.join([str(x) for x in pos['SHOVEL']]))
