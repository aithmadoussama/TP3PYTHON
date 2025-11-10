
class Document:
    def __init__(self, title, anne):
        self.title = title 
        self.anne = anne 
    
    def afficher(self) :
        print(f"titre : {self.title}  anne : {self.anne}")
