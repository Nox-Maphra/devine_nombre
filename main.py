import random
import os
import json

FICHIER_SCORE = "scores.json"

def charger_scores():
    """Charge les scores depuis le fichier JSON ou crée un dictionnaire vide"""
    if not os.path.exists(FICHIER_SCORE):
        return {
            "facile": [],    # Liste des 3 meilleurs scores (avec date)
            "normal": [],
            "difficile": []
        }
    
    try:
        with open(FICHIER_SCORE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {
            "facile": [],
            "normal": [],
            "difficile": []
        }


def sauvegarder_scores(scores):
    """Sauvegarde les scores dans le fichier JSON"""
    try:
        with open(FICHIER_SCORE, "w", encoding="utf-8") as f:
            json.dump(scores, f, indent=2, ensure_ascii=False)
    except OSError:
        print("Impossible de sauvegarder les scores.")


def ajouter_score(scores, difficulte, score_partie):
    """Ajoute un score à la bonne difficulté et garde les 3 meilleurs (gère les égalités par date récente)"""
    if difficulte not in scores:
        scores[difficulte] = []
    
    # Ajouter le nouveau score avec date (timestamp pour trier précisément)
    import datetime
    date_str = datetime.datetime.now().strftime("%d/%m %H:%M")
    timestamp = datetime.datetime.now().timestamp()  # ← NOUVEAU : pour trier les égalités
    nouveau_score = {
        "score": score_partie,
        "date": date_str,
        "timestamp": timestamp  # ← NOUVEAU : permet de départager les égalités
    }
    
    # Ajouter à la liste
    scores[difficulte].append(nouveau_score)
    
    # Trier d'abord par score (décroissant), puis par date récente (timestamp croissant)
    scores[difficulte] = sorted(
        scores[difficulte], 
        key=lambda x: (x["score"], -x["timestamp"]),  # ← MODIFIÉ : score puis date récente
        reverse=True
    )[:3]
    
    # Sauvegarder immédiatement
    sauvegarder_scores(scores)



def afficher_tableau_scores(scores):
    """Affiche un joli tableau des top 3 par difficulté"""
    print("\n" + "="*60)
    print("🏆 TABLEAU DES MEILLEURS SCORES 🏆")
    print("="*60)
    
    difficultes = {
        "facile": "Facile",
        "normal": "Normal", 
        "difficile": "Difficile"
    }
    
    for diff, nom in difficultes.items():
        print(f"\n{nom.upper()}:")
        if not scores[diff]:
            print("  Aucun score enregistré")
        else:
            for i, sc in enumerate(scores[diff], 1):
                print(f"  {i}. {sc['score']} pts - {sc['date']}")
    
    print("="*60 + "\n")


def choisir_difficulte():
    print("Choisis un niveau de difficulté :")
    print("1 - Facile   (nombre entre 1 et 50, 15 tentatives)")
    print("2 - Normal   (nombre entre 1 et 100, 10 tentatives)")
    print("3 - Difficile(nombre entre 1 et 200, 7 tentatives)")

    while True:
        choix = input("Entre 1, 2 ou 3 : ")
        if choix == "1":
            return "facile", 1, 50, 15     
        elif choix == "2":
            return "normal", 1, 100, 10
        elif choix == "3":
            return "difficile", 1, 200, 7
        else:
            print("Choix invalide, merci de taper 1, 2 ou 3.")



def jouer_une_partie(nombre_min, nombre_max, tentatives_max):
    # Afficher un message de bienvenue pour la partie
    print("=======================================")
    print("Nouvelle partie de 'Devine le nombre' !")
    print(f"L'ordinateur va choisir un nombre entre {nombre_min} et {nombre_max}.")
    print("=======================================")

    # Générer un nombre aléatoire
    nombre_secret = random.randint(nombre_min, nombre_max)

    print(f"J'ai choisi un nombre entre {nombre_min} et {nombre_max}. Essaie de le deviner !")

    # Compteur de tentatives
    tentatives = 0

    # Boucle principale du jeu
    while tentatives < tentatives_max:
        # Boucle pour sécuriser la saisie
        while True:
            saisie = input(f"Essai {tentatives + 1}/{tentatives_max} - Entre ton nombre : ")
            try:
                tentative = int(saisie)
                break
            except ValueError:
                print("Ce n'est pas un nombre valide, essaye encore.")

        tentatives += 1

        # Comparer la tentative et le nombre secret
        if tentative < nombre_secret:
            print("C'est plus grand !")
        elif tentative > nombre_secret:
            print("C'est plus petit !")
        else:
            print("=======================================")
            print(f"Félicitations ! Tu as deviné le nombre secret en {tentatives} tentative(s) !")
            print("=======================================")
            # Calcul du score : plus tu trouves vite, plus le score est élevé
            score = tentatives_max - tentatives + 1
            print(f"Ton score pour cette partie est : {score}")
            return score  # renvoyer le score de la partie

    # Si on a utilisé toutes les tentatives sans trouver
    print("---------------------------------------")
    print("Dommage, tu as utilisé toutes tes tentatives !")
    print("Le nombre secret était :", nombre_secret)
    print("---------------------------------------")

    # Score nul en cas d'échec
    score = 0
    print(f"Ton score pour cette partie est : {score}")
    return score


def demander_rejouer():
    while True:
        reponse = input("Veux-tu rejouer ? (o/n) : ").strip().lower()
        if reponse in ("o", "oui"):
            return True
        elif reponse in ("n", "non"):
            return False
        else:
            print("Réponse invalide, merci de répondre par 'o' ou 'n'.")


def main():
    print("=======================================")
    print("Bienvenue dans le jeu 'Devine le nombre' !")
    print("=======================================")

    # Charger tous les scores
    scores = charger_scores()
    
    # Afficher le tableau des scores au démarrage
    afficher_tableau_scores(scores)

    continuer = True
    while continuer:
        # Obtenir la difficulté ET son nom
        difficulte_nom, nombre_min, nombre_max, tentatives_max = choisir_difficulte()  # ← MODIFIÉ
        
        print("---------------------------------------")
        print(f"Tu as choisi : {difficulte_nom}")
        print(f"Nombre entre {nombre_min} et {nombre_max}, {tentatives_max} tentatives.")
        print("---------------------------------------")

        # Jouer et récupérer le score
        score_partie = jouer_une_partie(nombre_min, nombre_max, tentatives_max)

        # Ajouter le score à la bonne catégorie
        ajouter_score(scores, difficulte_nom, score_partie)
        
        # Afficher le nouveau tableau mis à jour
        print("\nMise à jour des scores :")
        afficher_tableau_scores(scores)

        continuer = demander_rejouer()

    print("Merci d'avoir joué, à bientôt !")



if __name__ == "__main__":
    main()
