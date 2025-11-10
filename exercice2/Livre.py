from document import Document

class Livre (Document):
    def __init__(self, title, anne, auteur):
        super().__init__(title, anne)
        self.auteur = auteur 
    def afficher(self):
        print(f"Livre: {self.title} par {self.auteur} ({self.anne})")
    
    