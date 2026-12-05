"""
generates cycle in 3d grid by first filling the grid with 2x2x2 cycles
then randomly connecting them with dfs
"""


from random import choice
from time import perf_counter


start = perf_counter()

sides = [4,4,4]

staringcycle = [[
    [1,1,1],
    [0,0,0],
    [1,1,1]
    ],[
    [1,0,1],
    [0,0,0],
    [1,0,1]
    ],[
    [1,0,1],
    [1,0,1],
    [1,0,1]
    ]]

dsize = len(sides)

nsides = []
for side in sides:
    nsides.append(side//2)

def create_grid(dimensions,scycle):
    if len(dimensions) == 1:
        return [0] * dimensions[0]
    return [create_grid(dimensions[1:]) for _ in range(dimensions[0])]


d = create_grid(lsides)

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

d = create_grid(lsides)

pos = [1] * dsize  
ptc = [pos[:]]    
set_value(d, pos, 1)
setadj(d,pos,0,1,"o")
edges = checkedge(d,pos,0,"o")
for edge in edges:
    set_value(d,edge,"t")

while True:
    avdir = checkadj(d,pos,0,4)
    if len(checkadj(d,pos,1,1)) == 4:
        avdir=[]

    if not avdir:
        ptc.remove(pos)
        if len(ptc) == 0:
            break
        pos = choice(ptc)
        if turt:
            t.penup()
            t.goto(pos[0]*res,pos[1]*res)
            t.pendown()
        continue

    dir = choice(avdir)
    for i in range(2): 
        pos[dir[0]] += dir[1]
        set_value(d, pos, 1)
        setadj(d,pos,"t",1,"s")
        pos[dir[0]] += dir[1]
        set_value(d, pos, 1)
        setadj(d,pos,0,1,"o")
        edges = checkedge(d,pos,0,"o")
        for edge in edges:
            set_value(d,edge,"t")

    if turt:
        t.goto(pos[0]*res,pos[1]*res)

    ptc.append(pos[:])
    pos = choice(ptc)

    if turt:
        t.penup()
        t.goto(pos[0]*res,pos[1]*res)
        t.pendown()



open("3dmaze.txt","w").write(str(d).replace("'", '"'))

end = perf_counter()

print(f"time {end-start} seconds")