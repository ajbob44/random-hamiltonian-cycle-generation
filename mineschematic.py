import mcschematic
import json
from time import perf_counter

blocks = ["air","white_wool", "black_wool","black_wool","red_wool","stone","gray_stained_glass"]
start = perf_counter()
f = open("cycle.txt", "r")
maze = json.loads(f.read())
f.close()

schem = mcschematic.MCSchematic()

def get_value(container, indices):
    for i in indices:
        if i < 0:
            return 0
        try:
            container = container[i]
        except Exception:
            return 0
    return container 

lsides = [len(maze)]
side = [0]
while True:
    try:
        lsides.append(len(get_value(maze,side)))
    except Exception:
        break
    side.append(0)

for i in range(lsides[0]):
    for j in range(lsides[1]):
        for k in range(lsides[2]):
            schem.setBlock((i, j, k), blocks[maze[i][j][k]])

schem.save("mazes", "maze", mcschematic.Version.JE_1_20_1)

print(f"time to generate {perf_counter()-start}")