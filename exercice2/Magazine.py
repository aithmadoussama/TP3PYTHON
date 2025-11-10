from document import Document
class Magazine (Document):
    def __init__(self, title, anne, numero):
        super().__init__(title, anne)
        self.numero = numero 
    
    def afficher(self):
        print(f"Magazine: {self.title} No. {self.numero} ({self.anne})")
