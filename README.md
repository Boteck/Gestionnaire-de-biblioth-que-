# 📚 Système de Gestion de Bibliothèque

Un système complet de gestion de bibliothèque en ligne de commande développé en Python.

## ✨ Fonctionnalités

### Gestion des Livres
- ✅ Ajouter, supprimer et modifier des livres
- ✅ Affichage de tous les livres avec leur statut
- ✅ Vérification de disponibilité avant suppression

### Gestion des Emprunts
- ✅ Emprunter un livre disponible
- ✅ Retourner un livre avec calcul automatique des pénalités
- ✅ Affichage des livres empruntés avec emprunteur et dates

### Recherche
- ✅ Recherche par titre, auteur, genre ou ISBN
- ✅ Affichage clair des résultats

### Persistance des Données
- ✅ Sauvegarde automatique après chaque opération
- ✅ Chargement des données au démarrage
- ✅ Format JSON pour une meilleure lisibilité

### Fonctionnalités Bonus
- ✅ Dates d'échéance pour les emprunts (14 jours par défaut)
- ✅ Calcul automatique des pénalités de retard (0.50€/jour)
- ✅ Statistiques détaillées de la bibliothèque

## 🚀 Installation

1. Assurez-vous d'avoir Python 3.7 ou supérieur installé
2. Clonez ou téléchargez les fichiers du projet
3. Aucune dépendance externe n'est requise

## 📖 Utilisation

### Lancement du programme
```bash
python main.py
```

### Structure des fichiers
```
projet/
├── livre.py          # Modèle de données
├── bibliotheque.py   # Logique métier
├── main.py           # Interface utilisateur
└── README.md         # Documentation
```

### Menu principal
```
1. 📕 Gestion des livres
2. 📖 Gestion des emprunts
3. 🔍 Recherche de livres
4. 💾 Sauvegarder les données
5. 📊 Statistiques
0. 🚪 Quitter
```

## 🗂️ Structure du projet

| Fichier | Rôle |
|---|---|
| `livre.py` | Classe `Livre` : modèle, sérialisation JSON |
| `bibliotheque.py` | Classe `Bibliotheque` : logique métier, persistance |
| `main.py` | Interface CLI : menus, saisie utilisateur |

## ⚙️ Paramètres par défaut

| Paramètre | Valeur |
|---|---|
| Durée d'emprunt | 14 jours |
| Pénalité de retard | 0.50 € / jour |
| Fichier de données | `bibliotheque.json` |

## 💾 Format des données

Les données sont sauvegardées dans `bibliotheque.json` :

```json
{
  "livres": {
    "978-xxx": {
      "titre": "...",
      "auteur": "...",
      "genre": "...",
      "isbn": "978-xxx",
      "disponible": true,
      "emprunteur": null,
      "date_emprunt": null,
      "date_retour_prevue": null
    }
  },
  "duree_emprunt_jours": 14,
  "penalite_par_jour_retard": 0.5
}
```

## 🐍 Version Python

Python **3.7+** requis (f-strings, `datetime.fromisoformat`).
