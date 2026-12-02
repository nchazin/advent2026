from collections import defaultdict
from functools import reduce
from operator import mul

cats = defaultdict(int)

with open('input.txt') as f:
   for line in f:
     y = line.strip()
     cats[y] += 1

asc_scores = dict(sorted(cats.items(), key=lambda item: item[1]))

vals = list(asc_scores)[-3:]
max = reduce(mul, map(int, vals))
vals = list(asc_scores)[:3]
min =  reduce(mul, map(int, vals))

print(f"max: {max}  min: {min}")
