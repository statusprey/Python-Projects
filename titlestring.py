def titlestring(txt):
  # return all(word[0].isupper() for word in txt.split() if word)
  return txt.istitle()
print(titlestring("A Mind Boggling Achievement"))