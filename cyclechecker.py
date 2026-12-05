"""
this checks if it actually made a cycle
"""


import json
from itertools import product
from time import perf_counter
start = perf_counter()

d = json.loads(open("cycle.txt","r").read())


def get_value(container, indices):
    for i in indices:
        if i < 0:
            return 0
        try:
            container = container[i]
        except Exception:
            return 0
    return container 

def set_value(container, indices, value):
    for i in indices[:-1]:
        container = container[i]
    container[indices[-1]] = value 

lsides = [len(d)]
side = [0]
while True:
    try:
        lsides.append(len(get_value(d,side)))
    except Exception:
        break
    side.append(0)

def checkadj(container, pos, t):
    dirs = []
    for i in range(len(lsides)):
        for step in [-1,1]:
            tpos = list(pos)[:]
            tpos[i] += step
            if get_value(container, tpos) == t:
                dirs.append([i, step])
    return dirs

good = True
total = 0
wrongs = 0

for pos in product(*(range(side) for side in lsides)):
    if get_value(d,pos) == 1:
        if len(checkadj(d,pos,1)) !=2:
            good = False
            wrongs+=1
            print(pos)
            print(len(checkadj(d,pos,1)))
        else:
            total+=1

print(f"is good?: {good}")
print(f"wrongs = {wrongs}")
print(f"number of things = {total}")
spos = side[:]
while True:
    set_value(d,spos,0)
    dir = checkadj(d,spos,1)
    if not dir:
        break
    else:
        dir = dir[0]
    spos[dir[0]]+=dir[1]
cycle = False
for pos in product(*(range(side) for side in lsides)):
    if get_value(d,pos) == 1:
        cycle = True
        break
if cycle:
    print("MULTIPLE CYCLES!!!!")
else:
    print("just one cycle: good")


end = perf_counter()

print(f"time {end-start} seconds")