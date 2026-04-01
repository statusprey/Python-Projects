def imposter(i, p):
  return str(round(100 * (i / p), 2)) + "%"
print(imposter(1, 10))
print(imposter(2, 5))
print(imposter(1, 8))