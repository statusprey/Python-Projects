def concat(list1, list2):
  list1.extend(list2)
  return list1
a = [1, 3, 5]
b = [2, 6, 8]
print(concat(a, b))