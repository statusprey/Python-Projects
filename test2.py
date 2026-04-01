def last(x):
  return x[-1]
def second(x):
  return x[1]
names = ['Zoe', 'Michael', 'Andrew', 'George']
names.sort(key = second)
print(names)