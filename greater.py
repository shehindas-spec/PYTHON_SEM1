list = input("Enter the integers seperated by space").split()
result = []
for i in list:
    n=int(i)
    if n>100:
        result.append("Over")
    else:
        result.append(n)
print(result)