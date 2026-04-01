class CoffeeShop:
  def __init__(self, name, menu):
    self.name = name
    self.menu = menu
    self.orders = []
  def add_order(self, menu_item):
    for i in range(len(self.menu)):
      if self.menu[i].get("name") == menu_item:
        self.orders.append(menu_item)
        return "Item Added."
    return "This item is currently unavailable!"
  def fulfill_order(self):
    if self.orders != []:
      order_item = self.orders.pop(0)
      return "The " + order_item + " is ready!"
    return "All orders have been fulfilled!"
  def list_orders(self):
    return self.orders
  def due_amount(self):
    price = 0
    for order in self.orders:
      for item in self.menu:
        if item["name"] == order:
          price += item["price"]
    return price
  def cheapest_item(self):
    cheap_name = ""
    cheap = self.menu[0]["price"]
    for item in self.menu:
      if item["price"] < cheap:
        cheap_name = item["name"]
        cheap = item["price"]
    return cheap_name    
  def drinks_only(self):
    drinks = []
    for item in self.menu:
      if item["type"].lower() == "drink":
        drinks.append(item["name"])
    return drinks
  def food_only(self):
    food = []
    for item in self.menu:
      if item["type"].lower() == "food":
        food.append(item["name"])
    return food


menu = [
  {"name":"coffee", "type":"drink", "price":3.50}, 
  {"name":"toast", "type":"food", "price":5.50},
  {"name":"water", "type":"drink", "price":1.75},
  {"name":"eggs", "type":"food", "price":8.00},
  {"name":"orange juice", "type":"drink", "price":2.25}
]
shop = CoffeeShop("Vedant",menu)
print(shop.add_order("coffee"))
print(shop.add_order("eggs"))
print(shop.add_order("orange juice"))
print(shop.list_orders())
print(shop.due_amount())
print(shop.fulfill_order())
print(shop.list_orders())
print(shop.fulfill_order())
print(shop.list_orders())
print(shop.fulfill_order())
print(shop.list_orders())
print(shop.cheapest_item())
print(shop.drinks_only())
print(shop.food_only())