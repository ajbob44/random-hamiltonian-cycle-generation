"""
generates cycle in 3d grid by first filling the grid with 2x2x2 cycles
then randomly connecting them with bfs
"""


from random import choice,randint
from time import perf_counter
from copy import deepcopy
import itertools

start = perf_counter()

sides = [100,100,100]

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

dsize = len(sides)

nsides = []
for side in sides:
    nsides.append(side//2)

d = deepcopy(staringcycle3)


#I bet i could make this faster but it works so its fine
for i in range(4):
    for j in range(4):
        d[i][j]*=nsides[0]
for i in range(4):
    d[i] = list(itertools.chain.from_iterable([deepcopy(d[i]) for x in range(nsides[1])]))
d = list(itertools.chain.from_iterable([deepcopy(d) for x in range(nsides[2])]))

#grid setup

#getvalue returns None if out of bounds
def get_value(container, indices):
    for i in indices:
        if i < 0:
            return None
        try:
            container = container[i]
        except Exception:
            return None
    return container 

def set_value(container, indices, value):
    for i in indices[:-1]:
        container = container[i]
    container[indices[-1]] = value 


#checks adjacent values at pos for t moving steps steps
def checkadj(container, pos, t,steps):
    dirs = []
    for i in range(dsize):
        for step in [-1,1]:
            tpos = list(pos)[:]
            tpos[i] += steps*step
            if get_value(container, tpos) == t:
                dirs.append([i, step])
    return dirs

def setadj(container, pos, t, steps,value):
    dirs = checkadj(container,pos,t,steps)
    for dir in dirs:
        tpos = pos[:]
        tpos[dir[0]]+=dir[1]
        set_value(container,tpos,value)

def checkedge(container, pos, t,td):
    paths = checkadj(container,pos,td,1)
    edges = []
    for dir in paths:
        path = pos[:]
        path[dir[0]]+=dir[1]
        for sdir in paths:
            if sdir[0] != dir[0]:
                tpos = path[:]
                tpos[sdir[0]]+=sdir[1]
                if get_value(container,tpos) == t:
                    edges.append(tpos)
    ndedges = []
    [ndedges.append(x) for x in edges if x not in ndedges]
    return ndedges


#string pos and ptc
pos = [1] * dsize  
ptc = [pos[:]]    
set_value(d, pos, 2)
ptcindex = 0

while True:
    #get available dirs
    avdir = checkadj(d,pos,0,4)


    #if no available dirs bactrack randomly
    if not avdir:
        #ptc.pop(ptcindex)
        ptc.remove(pos)
        if len(ptc) == 0:
            break
        #ptcindex = randint(0,len(ptc)-1)
        #pos = ptc[ptcindex][:]
        pos = choice(ptc)
        continue

    #random choice dir
    dir = choice(avdir)

    #if dimension of choice dir = 0 gotta do the special double break connect thing
    if dir[0] == 0:
        pos[dir[0]]+=dir[1]
        set_value(d,pos,2)
        for ddirs in checkadj(d,pos,1,1):
            tdelete = pos[:]
            tdelete[ddirs[0]]+=ddirs[1]
            set_value(d,tdelete,0)

        pos[dir[0]]+=dir[1]*2
        set_value(d,pos,2)
        for ddirs in checkadj(d,pos,1,1):
            tdelete = pos[:]
            tdelete[ddirs[0]]+=ddirs[1]
            set_value(d,tdelete,0)
        pos[dir[0]]-=dir[1]

        for edge in checkedge(d,pos,0,0):
            set_value(d,edge,1)
        pos[dir[0]]+=dir[1]*2
        set_value(d,pos,2)
    else:
        #clockwise or couterclockwise depending on the tiling
        if dir[0] == 1:
            sdir = [2,dir[1]]
        if dir[0] == 2:
            sdir = [1,-dir[1]]
        if (((pos[1]-1)//4)+((pos[2]-1)//4))%2 == 0:
            sdir[1]*=-1
        pos[dir[0]]+=dir[1]
        pos[sdir[0]]+=sdir[1]
        set_value(d,pos,0)
        pos[dir[0]]+=dir[1]
        for step in [1,-1]:
            pos[0]+=step
            set_value(d,pos,1)
            pos[0]-=step
        pos[dir[0]]+=dir[1]
        set_value(d,pos,0)
        pos[sdir[0]]-=sdir[1]
        pos[dir[0]]+=dir[1]
        set_value(d,pos,2)




    ptc.append(pos[:])
    #ptcindex = randint(0,len(ptc)-1)
    #pos = ptc[ptcindex][:]
    pos = choice(ptc)





open("cycle.txt","w").write(str(d).replace("'", '"'))

end = perf_counter()

print(f"time {end-start} seconds")