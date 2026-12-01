import collections
import math
import sys

# Part 1.
d = collections.defaultdict(int)
for line in open(sys.argv[1], 'r'):
  d[line] += 1

d = sorted([(v, k) for k, v in d.items()])

print(math.prod(int(k) for v, k in d[-3:]))

# Part 2.
print(math.prod(int(k) for v, k in d[:3]))
