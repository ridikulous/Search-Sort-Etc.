
from random import randint
randomList=[]
for i in range(0,100):
  randomList.append(randint(0,100))
print(randomList)
def sort(randomList):
  for i in range(len(randomList)):
    for k in range(i, len(randomList)):
      if randomList[i]>randomList[k]:
        y=randomList[i]
        randomList[i]=randomList[k]
        randomList[k]=y
  print(randomList)
sort(randomList)