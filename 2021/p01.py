# %% Initialization and input parsing
import os

def log(text):
    print(text)

# Determine repository path and input file location - Cf. diff Python <> Jupyter notebook
repositoryPath=os.getcwd()
if not repositoryPath.endswith("2021"):
    repositoryPath += "\\2021"
dataFile = repositoryPath + "\\p01-input.txt"

items = []
f = open(dataFile, "r")
for x in f:
    # log("line:".format(x))
    items.append(int(x))
f.close()

# %% Stage 1 :
increaseCount = 0
for i in range(0+1, len(items)):
    if (items[i] > items[i-1]):
        increaseCount = increaseCount+1

log("increaseCount : {}".format(increaseCount))

# %% Stage 2 :
slidingIncreaseCount = 0
for i in range(0+3, len(items)):
    sumA = items[i]+items[i-1]+items[i-2]
    sumPrev = items[i-1]+items[i-2]+items[i-3]
    if (sumA > sumPrev):
        slidingIncreaseCount = slidingIncreaseCount+1

log("slidingIncreaseCount : {}".format(slidingIncreaseCount))
