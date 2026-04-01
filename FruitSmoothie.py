class Smoothie:
  def __init__(self, ingredients):
    self.ingredients = ingredients
    self.total_cost = 0
  def get_cost(self):
    for i in self.ingredients:
      if i == "Strawberries":
        self.total_cost+=1.50
      if i == "Banana":
        self.total_cost+=0.50
      if i == "Mango":
        self.total_cost+=2.50
      if i == "Blueberries":
        self.total_cost+=1.00
      if i == "Raspberries":
        self.total_cost+=1.00
      if i == "Apple":
        self.total_cost+=1.75
      if i == "Pineappple":
        self.total_cost+=3.50
    return "$" + str(self.total_cost)
  def get_price(self):
    total_price = self.total_cost + self.total_cost * 1.5
    return "$" + str(total_price) 
  def get_name(self):
    if len(self.ingredients) == 1:
      return self.ingredients[0] + " Smoothie"
    else:
      fusion = ""
      self.ingredients.sort()
      for i in self.ingredients:
        fusion+= i + " "
      fusion+= "Fusion"
      return fusion
s1 = Smoothie(["Banana"])

print(s1.ingredients)

print(s1.get_cost())

print(s1.get_price())

print(s1.get_name())

s2 = Smoothie(["Raspberries", "Strawberries", "Blueberries"])

print(s2.ingredients)

print(s2.get_cost())

print(s2.get_price())

print(s2.get_name())