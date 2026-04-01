class Country:
  def __init__(self, name, population, area):
    self.name = name
    self.population = population
    self.area = area
    if self.population > 250000000 or self.area > 3000000:
      self.is_big = True
    else:
      self.is_big = False
  def compare_pd(self, country):
    pd1 = self.population/self.area
    pd2 = country.population/country.area
    if pd1 > pd2:
      return self.name + " has a larger population density than " + country.name
    else:
      return self.name + " has a smaller population density than " + country.name
australia = Country("Australia", 23545500, 7692024)
andorra = Country("Andorra", 76098, 468)

print(australia.is_big)
print(andorra.is_big)
print(andorra.compare_pd(australia))