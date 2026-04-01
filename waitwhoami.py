class Amnesia:
  def __init__(self):
    self.memories = dict()
  def add(self, **kwargs):
    memory = {}
    for key, value in kwargs.items():
      memory.update({key:value})
    self.memories.update(memory)
  def remember(self, memory):
    if memory not in self.memories:
      return False
    for m in self.memories:
      if m == memory:
        return self.memories[memory]
Person = Amnesia()
Person.add(name = "Vedant", age = "17", height = "5 feet 9 inches", gender = "M")
print(Person.remember("name"))
print(Person.remember("work"))
Person.add(work = "none")
print(Person.remember("work"))
print(Person.remember("gender"))