from livre import Livre
from datetime import datetime, timedelta, date
import json
import os

class Bibliotheque:
    """Classe principale gérant la bibliothèque"""
    
    def __init__(self, fichier_donnees="bibliotheque.json"):
        self.fichier_donnees = fichier_donnees
        self.livres = {}
        self.duree_emprunt_jours = 14  # Durée par défaut de l'emprunt en jours
        self.penalite_par_jour_retard = 0.5  # Pénalité en euros par jour de retard
        self.charger_donnees()
    
    def ajouter_livre(self, titre, auteur, genre, isbn):
        """Ajoute un nouveau livre à la bibliothèque"""
        if isbn in self.livres:
            raise ValueError(f"Un livre avec l'ISBN {isbn} existe déjà")
        
        livre = Livre(titre, auteur, genre, isbn)
        self.livres[isbn] = livre
        self.sauvegarder_donnees()
        print(f"✅ Livre '{titre}' ajouté avec succès!")
        return True
    
    def supprimer_livre(self, isbn):
        """Supprime un livre s'il n'est pas emprunté"""
        if isbn not in self.livres:
            raise ValueError(f"Aucun livre trouvé avec l'ISBN {isbn}")
        
        livre = self.livres[isbn]
        if not livre.disponible:
            raise ValueError(f"Impossible de supprimer '{livre.titre}' car il est actuellement emprunté")
        
        titre = livre.titre
        del self.livres[isbn]
        self.sauvegarder_donnees()
        print(f"✅ Livre '{titre}' supprimé avec succès!")
        return True
    
    def modifier_livre(self, isbn, titre=None, auteur=None, genre=None):
        """Modifie les informations d'un livre"""
        if isbn not in self.livres:
            raise ValueError(f"Aucun livre trouvé avec l'ISBN {isbn}")
        
        livre = self.livres[isbn]
        if titre:
            livre.titre = titre
        if auteur:
            livre.auteur = auteur
        if genre:
            livre.genre = genre
        
        self.sauvegarder_donnees()
        print(f"✅ Livre '{livre.titre}' modifié avec succès!")
        return True
    
    def emprunter_livre(self, isbn, emprunteur):
        """Emprunte un livre si disponible"""
        if isbn not in self.livres:
            raise ValueError(f"Aucun livre trouvé avec l'ISBN {isbn}")
        
        livre = self.livres[isbn]
        if not livre.disponible:
            raise ValueError(f"Le livre '{livre.titre}' n'est pas disponible")
        
        livre.disponible = False
        livre.emprunteur = emprunteur
        livre.date_emprunt = datetime.now().isoformat()
        livre.date_retour_prevue = (datetime.now() + timedelta(days=self.duree_emprunt_jours)).isoformat()
        
        self.sauvegarder_donnees()
        print(f"✅ '{livre.titre}' emprunté par {emprunteur}")
        print(f"📅 Date de retour prévue: {livre.date_retour_prevue.split('T')[0]}")
        return True
    
    def retourner_livre(self, isbn):
        """Retourne un livre et calcule les pénalités éventuelles"""
        if isbn not in self.livres:
            raise ValueError(f"Aucun livre trouvé avec l'ISBN {isbn}")
        
        livre = self.livres[isbn]
        if livre.disponible:
            raise ValueError(f"Le livre '{livre.titre}' n'est pas emprunté")
        
        # Calcul des pénalités de retard
        penalite = 0
        if livre.date_retour_prevue:
            date_retour_prevue = datetime.fromisoformat(livre.date_retour_prevue)
            if datetime.now() > date_retour_prevue:
                jours_retard = (datetime.now() - date_retour_prevue).days
                penalite = jours_retard * self.penalite_par_jour_retard
                print(f"⚠️ Retard de {jours_retard} jours - Pénalité: {penalite:.2f}€")
        
        livre.disponible = True
        emprunteur = livre.emprunteur
        livre.emprunteur = None
        livre.date_emprunt = None
        livre.date_retour_prevue = None
        
        self.sauvegarder_donnees()
        print(f"✅ '{livre.titre}' retourné par {emprunteur}")
        if penalite > 0:
            print(f"💰 Pénalité à payer: {penalite:.2f}€")
        return penalite
    
    def afficher_tous_livres(self):
        """Affiche tous les livres de la bibliothèque"""
        if not self.livres:
            print("📚 Aucun livre dans la bibliothèque")
            return
        
        print("\n" + "="*60)
        print("📚 LISTE COMPLÈTE DES LIVRES")
        print("="*60)
        for isbn, livre in self.livres.items():
            print(livre)
            if not livre.disponible and livre.date_retour_prevue:
                date_retour = datetime.fromisoformat(livre.date_retour_prevue).strftime("%d/%m/%Y")
                print(f"   📅 Retour prévu: {date_retour}")
            print("-" * 40)
    
    def afficher_livres_empruntes(self):
        """Affiche tous les livres actuellement empruntés"""
        livres_empruntes = [l for l in self.livres.values() if not l.disponible]
        
        if not livres_empruntes:
            print("📖 Aucun livre emprunté actuellement")
            return
        
        print("\n" + "="*60)
        print("📖 LIVRES ACTUELLEMENT EMPRUNTÉS")
        print("="*60)
        for livre in livres_empruntes:
            date_emprunt = datetime.fromisoformat(livre.date_emprunt).strftime("%d/%m/%Y")
            date_retour = datetime.fromisoformat(livre.date_retour_prevue).strftime("%d/%m/%Y")
            print(f"📕 {livre.titre} - {livre.auteur}")
            print(f"   👤 Emprunteur: {livre.emprunteur}")
            print(f"   📅 Emprunté le: {date_emprunt}")
            print(f"   📅 Retour prévu: {date_retour}")
            print("-" * 40)
    
    def rechercher_livres(self, critere, valeur):
        """Recherche des livres par titre, auteur, genre ou ISBN"""
        valeur = valeur.lower()
        resultats = []
        
        for livre in self.livres.values():
            if critere == "titre" and valeur in livre.titre.lower():
                resultats.append(livre)
            elif critere == "auteur" and valeur in livre.auteur.lower():
                resultats.append(livre)
            elif critere == "genre" and valeur in livre.genre.lower():
                resultats.append(livre)
            elif critere == "isbn" and valeur == livre.isbn.lower():
                resultats.append(livre)
        
        if not resultats:
            print(f"❌ Aucun livre trouvé pour {critere} = '{valeur}'")
            return []
        
        print(f"\n🔍 RÉSULTATS DE RECHERCHE ({len(resultats)} livre(s))")
        print("="*50)
        for livre in resultats:
            print(livre)
            print("-" * 30)
        
        return resultats
    
    def sauvegarder_donnees(self):
        """Sauvegarde les données dans un fichier JSON"""
        try:
            donnees = {
                'livres': {isbn: livre.to_dict() for isbn, livre in self.livres.items()},
                'duree_emprunt_jours': self.duree_emprunt_jours,
                'penalite_par_jour_retard': self.penalite_par_jour_retard
            }
            with open(self.fichier_donnees, 'w', encoding='utf-8') as f:
                json.dump(donnees, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"❌ Erreur lors de la sauvegarde: {e}")
            return False
    
    def charger_donnees(self):
        """Charge les données depuis un fichier JSON"""
        if not os.path.exists(self.fichier_donnees):
            print("📁 Aucune donnée existante trouvée. Démarrage avec une bibliothèque vide.")
            return
        
        try:
            with open(self.fichier_donnees, 'r', encoding='utf-8') as f:
                donnees = json.load(f)
            
            self.livres = {}
            for isbn, livre_data in donnees.get('livres', {}).items():
                self.livres[isbn] = Livre.from_dict(livre_data)
            
            self.duree_emprunt_jours = donnees.get('duree_emprunt_jours', 14)
            self.penalite_par_jour_retard = donnees.get('penalite_par_jour_retard', 0.5)
            
            print(f"✅ Données chargées avec succès! {len(self.livres)} livre(s) en mémoire.")
        except Exception as e:
            print(f"❌ Erreur lors du chargement: {e}")
            print("📁 Démarrage avec une bibliothèque vide.")
