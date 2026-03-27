
from random import randint
randomList=[]
for i in range(0,10):
  randomList.append(randint(0,100))
print("Original list:", randomList)

def sort(lst):
  if len(lst)>1:
    pivot=lst[0]
    temp1=[]
    temp2=[]
    for i in range(1, len(lst)):
      if lst[i]<pivot:
        temp1.append(lst[i])
      else:
        temp2.append(lst[i]) 

    temp1=sort(temp1)
    temp2=sort(temp2)
    temp1.append(pivot)
    temp1+=temp2
    return temp1
  return lst
print(sort(randomList))
