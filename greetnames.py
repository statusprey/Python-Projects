def greet_names(*args):
  greeting = 'Hi, '
  for name in args[:-1]:
    greeting += name + ", "
  return greeting[:-2] + ' and ' + args[-1]
print(greet_names("Adam","John","Stacy","Grace"))

def student_info(**kwargs):
  memories = {}
  for key, value in kwargs.items():
    print(key, '-->', value)
    memories.update({key:value})
  return memories

m = student_info(work='Programming', sport='Tennis', food='Mexican')
print(m)