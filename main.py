import random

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
            return  # Fin de la partie (victoire)

    # Si on a utilisé toutes les tentatives sans trouver
    print("---------------------------------------")
    print("Dommage, tu as utilisé toutes tes tentatives !")
    print("Le nombre secret était :", nombre_secret)
    print("---------------------------------------")


def main():
    # Pour l'instant, on joue une seule partie avec des valeurs par défaut
    nombre_min = 1
    nombre_max = 100
    tentatives_max = 10

    jouer_une_partie(nombre_min, nombre_max, tentatives_max)


if __name__ == "__main__":
    main()
