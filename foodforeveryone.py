class Person:
  def __init__(self, name, foodlike, foodhate):
    self.name = name
    self.foodlike = foodlike
    self.foodhate = foodhate
  def taste(self, food):
    if food in self.foodlike:
      return self.name + " eats the " + food + " and loves it!"
    elif food in self.foodhate:
      return self.name + " eats the " + food + " and hates it!"
    else:
      return self.name + " eats the " + food + "!"
p1 = Person("Sam", ["ice cream"], ["carrots"])
print(p1.taste("ice cream"))
print(p1.taste("cheese"))
print(p1.taste("carrots"))