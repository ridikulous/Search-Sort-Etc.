
from random import randint
randomList=[]
for i in range(0,4000):
  randomList.append(randint(0,100000))
print("Original list:", randomList)

def sort(lst, start, end):
  if (end > start):
    mid = (start + end) // 2
    sort(lst, start, mid)
    sort(lst, mid+1, end)
    merge(lst, start, mid, end)

def merge(lst, lower, mid, upper):
  arr1 = []
  arr2 = []

  for i in range(lower, mid + 1):
    arr1.append(lst[i])
  
  for j in range(mid + 1, upper + 1):
    arr2.append(lst[j])
  i = 0  
  j = 0
  while i < len(arr1) and j < len(arr2):
    if arr1[i] < arr2[j]:
      lst[lower] = arr1[i]
      i += 1
    else:
      lst[lower] = arr2[j]
      j += 1
    lower += 1
  while i < len(arr1):
    lst[lower] = arr1[i]
    i += 1
    lower += 1
  while j < len(arr2):
    lst[lower] = arr2[j]
    j += 1
    lower += 1

sort(randomList, 0, len(randomList) - 1)
print("Sorted list:", randomList)
