from copy import deepcopy

sides = [4,4,4]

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
    d[i]*=nsides[1]
d*=nsides[2]

open("startinggrid.txt","w").write(d)