def reverse(s):
  words = s.split()
  return " ".join(words[::-1])
print(reverse("the sky is blue"))