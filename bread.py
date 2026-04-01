def same_bread(sandwich1, sandwich2):
  return sandwich1[0] == sandwich2[0] and sandwich1[-1] == sandwich2[-1]
print(same_bread(["white bread", "lettuce", "white bread"],
  ["white bread", "tomato", "white bread"]))