rainbow = 'roygbvroygbv'
colors = [x for x in 'roygbv']

distances = {}
for x in colors:
    cur = rainbow.find(x)
    rem = rainbow[cur:]
    distances[x]  = {}
    for y in colors:
       next = rem.find(y)
       distances[x][y] = next 
       if x == y:
           distances[x][y] = 6


import pprint
pprint.pprint(distances)

with open('input.text','r') as f:
    pattern = f.read().strip()

cur = 'r'
distance = 0
for x in pattern:
    next = x
    distance+=distances[cur][next]
    cur = next

print(distance)


# optimal path of the next hop
order = 'rvbgyo'


distance2 = 0
prev = 'r'
for m in order:
    count = pattern.count(m)
    if count == 0:
        continue
    if m == 'r':
        distance2 += count*6
    else:
        jump = distances[prev][m] 
        distance2 += (count-1)*6 + jump
    prev = m

print(distance2)
