from copy import deepcopy
import itertools
from time import perf_counter

start = perf_counter()

sides = [10,10,10]

staringcycle3 = [[
    [1,1,1,0],
    [0,0,0,0],
    [1,1,1,0],
    [0,0,0,0]
    ],[
    [1,0,1,0],
    [0,0,0,0],
    [1,0,1,0],
    [0,0,0,0]
    ],[
    [1,0,1,0],
    [1,0,1,0],
    [1,0,1,0],
    [0,0,0,0]
    ],[
    [0,0,0,0],
    [0,0,0,0],
    [0,0,0,0],
    [0,0,0,0]
    ]]

staringcycle2 = [
    [1,1,1,0],
    [1,0,1,0],
    [1,1,1,0],
    [0,0,0,0]
    ]
dsize = len(sides)

nsides = []
for side in sides:
    nsides.append(side//2)

d = deepcopy(staringcycle3)


for i in range(4):
    for j in range(4):
        d[i][j]*=nsides[0]
for i in range(4):
    d[i] = list(itertools.chain.from_iterable([deepcopy(d[i]) for x in range(nsides[1])]))
d = list(itertools.chain.from_iterable([deepcopy(d) for x in range(nsides[2])]))


d[1][1][1] = 2

print(f"time to generate {perf_counter()-start}")


open("startinggrid.txt","w").write(str(d))