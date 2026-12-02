
import math


id_count = {}
for line in open('1/a.txt'):
    id = int(line.strip())
    if id_count.get(id) is None:
        id_count[id] = 1
    else:
        id_count[id] += 1
id_count = list(id_count.items())
id_count.sort(key=lambda x: x[1], reverse=False)
print(id_count[0:3])
print(math.prod([x[0] for x in id_count[0:3]]))
