class IceCream: 
  def __init__(self, flavor, num_sprinkles):
    self.flavor = flavor
    self.num_sprinkles = num_sprinkles
  def sweet(self):
    sweetness = 0
    if self.flavor == "plain":
      sweetness = 0
    elif self.flavor == "vanilla":
      sweetness = 5
    elif self.flavor == "chocolatechip":
      sweetness = 5
    elif self.flavor == "strawberry":
      sweetness = 10
    elif self.flavor == "chocolate":
      sweetness = 10
    return sweetness + self.num_sprinkles
def sweetest_icecream(icecreams):
  sweetest_icecream = 0
  for icecream in icecreams:
    if icecream.sweet() > sweetest_icecream:
      sweetest_icecream = icecream.sweet()
  return sweetest_icecream
ice1 = IceCream("chocolate", 13)         # value of 23
ice2 = IceCream("vanilla", 0)           # value of 5
ice3 = IceCream("strawberry", 7)         # value of 17
ice4 = IceCream("plain", 18)             # value of 18
ice5 = IceCream("chocolatechip", 3)      # value of 8
print(sweetest_icecream([ice1, ice2, ice3, ice4, ice5]))
print(sweetest_icecream([ice3, ice1]))
print(sweetest_icecream([ice3, ice5]))