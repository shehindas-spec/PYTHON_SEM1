l1=[]
l2=[]
print("Enter the items one by one.else press enter")
while True:
    item=input("Enter the first list item")
    if item=="":
        break
    l1.append(int(item))
while True:
    item=input("Enter the second list item")
    if item=="":
        break
    l2.append(int(item))
print("First list",l2)
print("Second list",l1)
le1=len(l1)
le2=len(l2)
if len(l1)==len(l2):
    print(f"The lenght of first list is {le1} and second is {le2}")
    print("SAME LENGHT")
else:
    print(f"The lenght of first list is {le1} and second is {le2}")
    print("NOT SAME")
sum1=0
for i in l1:
    sum1+=i
sum2=0
for i in l2:
    sum2+=i
print(f"First list {l1} sum is {sum1}")
print(f"First list {l2} sum is {sum2}")
if sum1==sum2:
    print(f"The sum of {l1} and {l2} are Same")
else:
    print(f"The sum of {l1} and {l2} are not Same")
l3=[]
for x in l1:
    if x in l2:
        l3.append(x)
        l2.remove(x)
print("Common",l3)