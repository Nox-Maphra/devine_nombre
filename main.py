import random

# Afficher un message de bienvenue
print("=======================================")
print("Bienvenue dans le jeu 'Devine le nombre' !")
print("L'ordinateur va choisir un nombre, à toi de le deviner.")
print("=======================================")

# Définir les limites du nombre à deviner
nombre_min = 1
nombre_max = 100

# Générer un nombre aléatoire entre 1 et 100
nombre_secret = random.randint(nombre_min, nombre_max)

print(f"J'ai choisi un nombre entre {nombre_min} et {nombre_max}. Essaie de le deviner !")

# Compteur de tentatives 
tentatives = 0 #Compteur de tentatives
tentatives_max = 10 # Nombre maximum de tentatives

# Boucle principale du jeu : tant que le nombre n'est pas deviné et que les tentatives sont inférieures au maximum
while tentatives < tentatives_max:
    # On boucle jusqu'à obtenir un entier valide de l'utilisateur
    # La partie avec try/except permet d’éviter que int(input(...)) lève une erreur si l’utilisateur tape du texte.
    while True:
        saisie = input(f"Essai {tentatives + 1}/{tentatives_max} - Entre ton nombre : ")
        try:
            tentative = int(saisie)
            break  # sortie de la boucle interne si conversion OK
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
        break  # Sortir de la boucle principale lorsque le nombre est deviné

# Si on a utilisé toutes les tentatives sans trouver
if tentatives == tentatives_max and tentative != nombre_secret:
    print("---------------------------------------")
    print("Dommage, tu as utilisé toutes tes tentatives !")
    print("Le nombre secret était :", nombre_secret)
    print("---------------------------------------")








