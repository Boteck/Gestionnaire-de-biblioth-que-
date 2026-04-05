from bibliotheque import Bibliotheque
import sys

def afficher_menu():
    """Affiche le menu principal"""
    print("\n" + "="*50)
    print("📚 SYSTÈME DE GESTION DE BIBLIOTHÈQUE")
    print("="*50)
    print("1. 📕 Gestion des livres")
    print("2. 📖 Gestion des emprunts")
    print("3. 🔍 Recherche de livres")
    print("4. 💾 Sauvegarder les données")
    print("5. 📊 Statistiques")
    print("0. 🚪 Quitter")
    print("="*50)

def menu_gestion_livres(biblio):
    """Menu de gestion des livres"""
    while True:
        print("\n" + "-"*40)
        print("📕 GESTION DES LIVRES")
        print("-"*40)
        print("1. Ajouter un livre")
        print("2. Supprimer un livre")
        print("3. Modifier un livre")
        print("4. Afficher tous les livres")
        print("5. Retour au menu principal")
        print("-"*40)
        
        choix = input("Votre choix: ")
        
        if choix == "1":
            try:
                print("\n--- AJOUT D'UN LIVRE ---")
                titre = input("Titre: ")
                auteur = input("Auteur: ")
                genre = input("Genre: ")
                isbn = input("ISBN: ")
                biblio.ajouter_livre(titre, auteur, genre, isbn)
            except Exception as e:
                print(f"❌ Erreur: {e}")
        
        elif choix == "2":
            try:
                print("\n--- SUPPRESSION D'UN LIVRE ---")
                isbn = input("ISBN du livre à supprimer: ")
                biblio.supprimer_livre(isbn)
            except Exception as e:
                print(f"❌ Erreur: {e}")
        
        elif choix == "3":
            try:
                print("\n--- MODIFICATION D'UN LIVRE ---")
                isbn = input("ISBN du livre à modifier: ")
                print("(Laisser vide pour ne pas modifier)")
                titre = input("Nouveau titre: ")
                auteur = input("Nouvel auteur: ")
                genre = input("Nouveau genre: ")
                biblio.modifier_livre(isbn, titre or None, auteur or None, genre or None)
            except Exception as e:
                print(f"❌ Erreur: {e}")
        
        elif choix == "4":
            biblio.afficher_tous_livres()
        
        elif choix == "5":
            break
        
        else:
            print("❌ Choix invalide!")

def menu_gestion_emprunts(biblio):
    """Menu de gestion des emprunts"""
    while True:
        print("\n" + "-"*40)
        print("📖 GESTION DES EMPRUNTS")
        print("-"*40)
        print("1. Emprunter un livre")
        print("2. Retourner un livre")
        print("3. Afficher les livres empruntés")
        print("4. Retour au menu principal")
        print("-"*40)
        
        choix = input("Votre choix: ")
        
        if choix == "1":
            try:
                print("\n--- EMPRUNT D'UN LIVRE ---")
                isbn = input("ISBN du livre à emprunter: ")
                emprunteur = input("Nom de l'emprunteur: ")
                biblio.emprunter_livre(isbn, emprunteur)
            except Exception as e:
                print(f"❌ Erreur: {e}")
        
        elif choix == "2":
            try:
                print("\n--- RETOUR D'UN LIVRE ---")
                isbn = input("ISBN du livre à retourner: ")
                biblio.retourner_livre(isbn)
            except Exception as e:
                print(f"❌ Erreur: {e}")
        
        elif choix == "3":
            biblio.afficher_livres_empruntes()
        
        elif choix == "4":
            break
        
        else:
            print("❌ Choix invalide!")

def menu_recherche(biblio):
    """Menu de recherche de livres"""
    while True:
        print("\n" + "-"*40)
        print("🔍 RECHERCHE DE LIVRES")
        print("-"*40)
        print("1. Par titre")
        print("2. Par auteur")
        print("3. Par genre")
        print("4. Par ISBN")
        print("5. Retour au menu principal")
        print("-"*40)
        
        choix = input("Votre choix: ")
        
        if choix == "1":
            titre = input("Titre à rechercher: ")
            biblio.rechercher_livres("titre", titre)
        
        elif choix == "2":
            auteur = input("Auteur à rechercher: ")
            biblio.rechercher_livres("auteur", auteur)
        
        elif choix == "3":
            genre = input("Genre à rechercher: ")
            biblio.rechercher_livres("genre", genre)
        
        elif choix == "4":
            isbn = input("ISBN à rechercher: ")
            biblio.rechercher_livres("isbn", isbn)
        
        elif choix == "5":
            break
        
        else:
            print("❌ Choix invalide!")

def menu_statistiques(biblio):
    """Affiche les statistiques de la bibliothèque"""
    print("\n" + "="*50)
    print("📊 STATISTIQUES DE LA BIBLIOTHÈQUE")
    print("="*50)
    
    total_livres = len(biblio.livres)
    livres_disponibles = sum(1 for l in biblio.livres.values() if l.disponible)
    livres_empruntes = total_livres - livres_disponibles
    
    print(f"📚 Total des livres: {total_livres}")
    print(f"✅ Livres disponibles: {livres_disponibles}")
    print(f"📖 Livres empruntés: {livres_empruntes}")
    
    if total_livres > 0:
        taux_emprunt = (livres_empruntes / total_livres) * 100
        print(f"📈 Taux d'emprunt: {taux_emprunt:.1f}%")
    
    # Compter par genre
    genres = {}
    for livre in biblio.livres.values():
        genres[livre.genre] = genres.get(livre.genre, 0) + 1
    
    if genres:
        print("\n📚 Répartition par genre:")
        for genre, count in sorted(genres.items()):
            print(f"   {genre}: {count} livre(s)")
    
    print("\n⚙️ Paramètres:")
    print(f"   Durée d'emprunt: {biblio.duree_emprunt_jours} jours")
    print(f"   Pénalité par jour de retard: {biblio.penalite_par_jour_retard}€")
    
    input("\nAppuyez sur Entrée pour continuer...")

def main():
    """Fonction principale du programme"""
    print("\n" + "🌟"*25)
    print("Bienvenue dans le Système de Gestion de Bibliothèque")
    print("🌟"*25)
    
    # Initialisation de la bibliothèque
    biblio = Bibliotheque()
    
    while True:
        afficher_menu()
        choix = input("Votre choix: ")
        
        if choix == "1":
            menu_gestion_livres(biblio)
        
        elif choix == "2":
            menu_gestion_emprunts(biblio)
        
        elif choix == "3":
            menu_recherche(biblio)
        
        elif choix == "4":
            if biblio.sauvegarder_donnees():
                print("✅ Données sauvegardées avec succès!")
            else:
                print("❌ Erreur lors de la sauvegarde!")
        
        elif choix == "5":
            menu_statistiques(biblio)
        
        elif choix == "0":
            print("\n💾 Sauvegarde des données avant de quitter...")
            biblio.sauvegarder_donnees()
            print("👋 Au revoir!")
            sys.exit(0)
        
        else:
            print("❌ Choix invalide! Veuillez réessayer.")

if __name__ == "__main__":
    main()
