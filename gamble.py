def gamble(prob, prize, pay):
  return prob * prize > pay
print(gamble(0.2, 50, 9))
print(gamble(0.2, 1, 2))