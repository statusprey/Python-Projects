def programmers(p1, p2, p3):
  programmers = [p1, p2, p3]
  highest = max(programmers)
  lowest = min(programmers)
  return highest - lowest
print(programmers(147, 33, 526))
print(programmers(33, 72, 74))
print(programmers(1, 5, 9))