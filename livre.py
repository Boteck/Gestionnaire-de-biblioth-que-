from datetime import datetime, date
import json

class Livre:
    """Classe représentant un livre dans la bibliothèque"""
    
    def __init__(self, titre, auteur, genre, isbn, disponible=True):
        self.titre = titre
        self.auteur = auteur
        self.genre = genre
        self.isbn = isbn
        self.disponible = disponible
        self.emprunteur = None
        self.date_emprunt = None
        self.date_retour_prevue = None
    
    def to_dict(self):
        """Convertit l'objet Livre en dictionnaire pour la sérialisation"""
        return {
            'titre': self.titre,
            'auteur': self.auteur,
            'genre': self.genre,
            'isbn': self.isbn,
            'disponible': self.disponible,
            'emprunteur': self.emprunteur,
            'date_emprunt': self.date_emprunt if self.date_emprunt else None,
            'date_retour_prevue': self.date_retour_prevue if self.date_retour_prevue else None
        }
    
    @classmethod
    def from_dict(cls, data):
        """Crée un objet Livre à partir d'un dictionnaire"""
        livre = cls(
            data['titre'],
            data['auteur'],
            data['genre'],
            data['isbn'],
            data['disponible']
        )
        livre.emprunteur = data.get('emprunteur')
        livre.date_emprunt = data.get('date_emprunt')
        livre.date_retour_prevue = data.get('date_retour_prevue')
        return livre
    
    def __str__(self):
        statut = "Disponible" if self.disponible else f"Emprunté par {self.emprunteur}"
        return f"{self.titre} - {self.auteur} ({self.genre}) - ISBN: {self.isbn} - {statut}"
