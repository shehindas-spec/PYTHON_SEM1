class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
    def area(self):
        return self.length * self.breadth
    def perimiter(self):
        return 2 * (self.length + self.breadth)
l1 = int(input("Enter the length 1: "))
b1 = int(input("Enter the breadth 1: "))
r1 = Rectangle(l1, b1)
print("Area of rectangle 1:", r1.area())
print("Perimeter of rectangle 1:", r1.perimiter())
l2 = int(input("Enter the length 2: "))
b2 = int(input("Enter the breadth 2: "))
r2 = Rectangle(l2, b2)
print("Area of rectangle 2:", r2.area())
print("Perimeter of rectangle 2:", r2.perimiter())
a1 = r1.area()
a2 = r2.area()
if a1 > a2:
    print(f"Area of rectangle 1 is higher ({a1})")
elif a1 == a2:
    print(f"Area of both rectangles is same ({a1} = {a2})")
else:
    print(f"Area of rectangle 2 is higher ({a2})")
