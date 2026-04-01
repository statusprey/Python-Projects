def makeid(first, last):
  first = first[0].lower()
  last = last[:3].capitalize()
  return first+last
print(makeid("mary", "lamb"))
print(makeid("John", "SMITH"))