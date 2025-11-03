#sum of list
n = int(input("Enter the list limit"))
l=[]
l2=0
for i in range(n):
    l1=int(input(f"Enter the {i+1} item"))
    l2=l2+l1
    l.append(l1)
print(f"The original list is {l} and the sum of l2 {l2}")
num=sum(l)
print(f"The sume of list is {num}")