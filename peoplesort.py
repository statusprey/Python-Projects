class Person:
  def __init__(self, firstname, lastname, age, label):
    self.firstname = firstname
    self.lastname = lastname
    self.age = age
    self.label = label
  def __str__(self):
    return self.label
def first(x):
  return x.firstname
def last(x):
  return x.lastname
def age(x):
  return x.age
def people_sort(people, sort_type):
  if sort_type == "firstname":
    people.sort(key = first)
  elif sort_type == "lastname":
    people.sort(key = last)
  elif sort_type == "age":
    people.sort(key = age)
  else:
    print("Please give an acceptable type (firstname, lastname, or age)")
  return people
p1 = Person("Michael", "Smith", 40, "p1")
p2 = Person("Alice", "Waters", 21, "p2")
p3 = Person("Zoey", "Jones", 29, "p3")

people = people_sort([p1, p2, p3], "age")
for person in people:
  print(person)  
