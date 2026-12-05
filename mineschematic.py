import mcschematic
import json

blocks = ["air","white_wool", "black_wool","black_wool","red_wool","stone","gray_stained_glass"]
sides = [40,40,40]

f = open("cycle.txt", "r")
maze = json.loads(f.read())
f.close()

schem = mcschematic.MCSchematic()

lsides = []
for side in sides:
    lsides.append((side-1)*2+1)

for i in range(lsides[0]):
    for j in range(lsides[1]):
        for k in range(lsides[2]):
            schem.setBlock((i, j, k), blocks[maze[i][j][k]])

schem.save("mazes", "maze", mcschematic.Version.JE_1_20_1)