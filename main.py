# Afficher un message de bienvenue et un texte explicatif de l'application

# Utiliser le module random pour générer un nombre secret
import random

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

# Demander une première devinette à l'utilisateur
# Permettre au joueur d'essayer plusieurs fois jusqu'à ce qu'il trouve le nombre secret
tentatives = 0 #Compteur de tentatives
tentatives_max = 10 # Nombre maximum de tentatives

while tentatives < tentatives_max:
    tentative = int(input(f"Essai {tentatives + 1}/{tentatives_max} - Entre ton nombre : "))
    tentatives += 1

# Utiliser if / elif / else pour comparer la tentative de l'utilisateur avec le nombre secret
    if tentative < nombre_secret:
        print("C'est plus grand !")
    elif tentative > nombre_secret:
        print("C'est plus petit !")
    else:
        print("=======================================")
        print(f"Félicitations ! Tu as deviné le nombre secret en {tentatives} tentative(s)!")
        print("=======================================")
        break # Sortir de la boucle lorsque le nombre est deviné

if tentatives == tentatives_max and tentative != nombre_secret:
    print("---------------------------------------")
    print("Dommage, tu as utilisé toutes tes tentatives ! Le nombre secret était :", nombre_secret)
    print("---------------------------------------")








