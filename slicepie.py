def equal_slices(total, num, each):
  if (num == 0):
    return True
  else:
    return num * each < total
print(equal_slices(11,2,5))