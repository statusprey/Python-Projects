def sort_by_length(string):
  string.sort(key=len)
  return string
print(sort_by_length(["Google", "Apple", "Microsoft"]))