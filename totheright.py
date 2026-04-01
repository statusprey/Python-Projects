class Menu:
  def __init__(self, items):
    self.items = items
    self.cursor = 0
  def display(self):
    result = []
    item = 0
    for i in self.items:
      if item == self.cursor:
        result.append(str(item))
      else:
        result.append(str(item))
      item= item + 1
    return "[" + ", ".join(result) + "]"
  def toright(self):
    self.cursor += 1
    if self.cursor == len(self.items):
      self.cursor = 0
    
menu = Menu([1, 2, 3])
print(menu.toright())
print(menu.toright())
print(menu.toright())