import collections
import sys

s, d = 'roygbv', collections.defaultdict(dict)
for x in range(6):
  for y in range(6):
    d[s[x]][s[y]] = 6 if x == y else (y - x + 6) % 6

# Part 1.
for pattern in open(sys.argv[1], 'r'):
  i, s = 'r', 0
  for p in pattern[:-1]:
    s += d[i][p]
    i = p
  print(pattern[:-1], s)

print()

# Part 2.
for pattern in open(sys.argv[1], 'r'):
  c = collections.Counter(pattern[:-1])
  i, s = 'r', 0
  while c.total():
    i, v = max([(k, d[i][k]) for k in c.elements()], key=lambda x: x[1])
    s += v
    c.subtract([i])
  print(pattern[:-1], s)
