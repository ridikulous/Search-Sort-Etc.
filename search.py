
randomList=[8, 17, 23, 35, 42, 46, 64, 71, 87, 100]

print(randomList)
def binarysearch(lst, start, end, target):
  if start > end:
      return -1 

  mid = (start + end) // 2
  print(mid)  

  if lst[mid] == target:
      return mid 
  elif lst[mid] < target:
      return binarysearch(lst, mid + 1, end, target)
  else:
      return binarysearch(lst, start, mid - 1, target)


target_value = int(input("Target? "))
result = binarysearch(randomList, 0, len(randomList) - 1, target_value)
print("Probably found @:", result)