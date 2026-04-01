def area(n, a):
  landmass = 148940000
  percent = round((a / landmass) * 100, 2)
  return n + " is " + str(percent) + " percent of the total world's landmass"
print(area("Russia", 17098242))
print(area("USA", 9372610))
print(area("Iran", 1648195))