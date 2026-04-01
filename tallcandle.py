def candle(candles):
  tallest = max(candles)
  return candles.count(tallest)
print(candle([3, 2, 1, 3]))