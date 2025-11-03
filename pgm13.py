n = int(input("How many items? "))
lst = []
for i in range(n):
    value = input(f"Enter colour {i+1}: ")
    lst.append(value)
print(f" These {lst} are the original list")
print(f"The first element is {lst[0]}")
print(f"The first element is {lst[-1]}")