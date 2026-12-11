# %% Initialization and input parsing
import os

def log(text):
    print(text)

# Determine repository path and input file location - Cf. diff Python <> Jupyter notebook
repositoryPath=os.getcwd()
if not repositoryPath.endswith("2021"):
    repositoryPath += "\\2021"
dataFile = repositoryPath + "\\p01-input.txt"

f = open(dataFile, "r")

# %% Stage 1 :
x_pos = 0
y_depth = 0
for line in f:
    items = line.split()
    if (items[0] == "forward"):
        x_pos = x_pos + int(items[1])
    elif (items[0] == "down"):
        y_depth = y_depth + int(items[1])
    elif (items[0] == "up"):
        y_depth = y_depth - int(items[1])
log("x_pos={}; depth={}; prod={}".format(x_pos, y_depth, x_pos*y_depth))
# Expected : 1762050

# %% Stage 2 :
x_pos = 0
y_depth = 0
z_aim = 0
f.seek(0)
for line in f:
    items = line.split()
    if (items[0] == "forward"):
        x_pos = x_pos + int(items[1])
        y_depth = y_depth+z_aim*int(items[1])
    elif (items[0] == "down"):
        z_aim = z_aim + int(items[1])
    elif (items[0] == "up"):
        z_aim = z_aim - int(items[1])
log("x_pos={}; depth={}; prod={}".format(x_pos, y_depth, x_pos*y_depth))
# Expected : 1855892637

f.close()
