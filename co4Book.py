class Publisher:
    def __init__(self,name):
        print("Publisher Class Is Activated")
        self.name=name
    def display(self):
        print(f"Publisher name is {self.name}")
class Book(Publisher):
    def __init__(self,name,title,author):
        super().__init__(name)
        print("Book Class Is Activated")
        self.title=title
        self.author=author
    def display(self):
        super().display()
        print(f"Tile {self.title}")
        print(f"Author {self.author}")
class Python(Book):
    def __init__(self,name,title,author,price,page):
        super().__init__(name,title,author)
        print("Python Class Is Activated")
        self.price=price
        self.page=page
    def display(self):
        super().display()
        print(f"Price {self.price}")
        print(f"Pages {self.page}")
book1= Python("DC","Aadujeevitham","Basheer",540,250)
book1.display()