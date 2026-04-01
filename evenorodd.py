def evenorodd(numbers):
  total = sum(numbers)
  if numbers == 0:
    return "even"
  elif total % 2 == 0:
    return "even"
  else:
    return "odd"
print(evenorodd([0, 1, 5]))