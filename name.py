name = input("Enter the name seperate by space").split()
count=0
for i in name:
    count +=i.lower().count('a')
print(count)