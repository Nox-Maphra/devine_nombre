import random
import os

FICHIER_SCORE = "scores.txt"

def lire_meilleur_score():
    # Si le fichier n'existe pas encore, on considère que le meilleur score est 0
    if not os.path.exists(FICHIER_SCORE):
        return 0

    try:
        with open(FICHIER_SCORE, "r", encoding="utf-8") as f:
            contenu = f.read().strip()
            if contenu == "":
                return 0
            return int(contenu)
    except ValueError:
        # Si le fichier est corrompu (pas un entier), on repart de 0
        return 0
    except OSError:
        # Si autre problème d'accès fichier
        return 0


def ecrire_meilleur_score(score):
    try:
        with open(FICHIER_SCORE, "w", encoding="utf-8") as f:
            f.write(str(score))
    except OSError:
        print("Impossible d'enregistrer le meilleur score.")

def choisir_difficulte():
    print("Choisis un niveau de difficulté :")
    print("1 - Facile   (nombre entre 1 et 50, 15 tentatives)")
    print("2 - Normal   (nombre entre 1 et 100, 10 tentatives)")
    print("3 - Difficile(nombre entre 1 et 200, 7 tentatives)")

    while True:
        choix = input("Entre 1, 2 ou 3 : ")
        if choix == "1":
            return 1, 50, 15
        elif choix == "2":
            return 1, 100, 10
        elif choix == "3":
            return 1, 200, 7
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

     # Lire le meilleur score existant
    meilleur_score = lire_meilleur_score()
    if meilleur_score > 0:
        print(f"Meilleur score actuel : {meilleur_score}")
    else:
        print("Aucun meilleur score enregistré pour l'instant.")

    continuer = True
    while continuer:
        # Choix de la difficulté au début de chaque partie
        nombre_min, nombre_max, tentatives_max = choisir_difficulte()
        print("---------------------------------------")
        print(f"Tu as choisi une partie avec un nombre entre {nombre_min} et {nombre_max}.")
        print(f"Tu disposes de {tentatives_max} tentatives.")
        print("---------------------------------------")

        # Récupérer le score de la partie
        score_partie = jouer_une_partie(nombre_min, nombre_max, tentatives_max)

        # Vérifier si on bat le meilleur score
        if score_partie > meilleur_score:
            print("Bravo ! Nouveau meilleur score ! 🎉")
            meilleur_score = score_partie
            ecrire_meilleur_score(meilleur_score)
        else:
            print(f"Meilleur score à battre : {meilleur_score}")

        jouer_une_partie(nombre_min, nombre_max, tentatives_max)

        # Demander si on veut rejouer
        continuer = demander_rejouer()

    print("Merci d'avoir joué, à bientôt !")



if __name__ == "__main__":
    main()
