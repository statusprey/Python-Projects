# while True:
#   inp = input('Enter a number: ')
#   if inp == 'exit':
#     print('Exiting!!')
#     break
#   inp = int(inp)
#   print(inp*100)
# for i in range(10):
#   print('Test')
# print(list(range(5, 51, 5)))

# for _ in range(5,11):
#   print('Test')

# for i in range(10,0,-2):
#   print(i)

# for color in ['red','blue','green','pink']:
#   print(color)

# sum = 0
# while True: 
#   num = input("Enter a number: ")
#   if num == 'stop':
#     break
#   try:
#     sum += int(num)
#   except ValueError:
#     print("Invalid Input: You must type either an integer or stop")
#     continue
# print('Sum: ', sum)

# print(list(range(10,25,2)))

# sum = 0
# for i in range(10,25,2):
#   sum += i
# print(sum)

mylist = [23,34,45,56,67,56]
print(type(mylist))
print(len(mylist))
print(mylist)
print(sum(mylist))
print(mylist[-3])