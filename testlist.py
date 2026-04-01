# thislist = ["apple", "banana", "cherry", "orange", "melon", "kiwi", "mango"]
# print("banana" in thislist)

# found = False
# for i in range(len(thislist)):
#     if "banana" == thislist[i]:
#         found = True
# if found:
#     print(True)
# else:
#     print(False)

thislist = ["apple", "banana", "cherry"]
otherlist = ["orange", "kiwi", "mango", "banana"]
thislist.extend(otherlist)
print(thislist)
thislist.clear()
print(thislist)