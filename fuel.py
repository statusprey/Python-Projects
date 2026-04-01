def fuel(fuel):
  if (fuel * 10 < 100):
    return 100
  else:
    return fuel * 10
print(fuel(15))
print(fuel(3))