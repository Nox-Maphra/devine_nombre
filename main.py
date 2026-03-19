# Afficher un message de bienvenue et un texte explicatif de l'application

# Utiliser le module random pour générer un nombre secret
import random

print("Bienvenue dans le jeu 'Devine le nombre' !")
print("L'ordinateur va choisir un nombre, à toi de le deviner.")

# Définir les limites du nombre à deviner
nombre_min = 1
nombre_max = 100

# Générer un nombre aléatoire entre 1 et 100
nombre_secret = random.randint(nombre_min, nombre_max)

print(f"J'ai choisi un nombre entre {nombre_min} et {nombre_max}. Essaie de le deviner !")

# Demander une première devinette à l'utilisateur
tentative = int(input("Entre ta première devinette : "))

if tentative < nombre_secret:
    print("C'est plus grand !")
elif tentative > nombre_secret:
    print("C'est plus petit !")
else:
    print("Félicitations ! Tu as deviné le nombre secret !")
    








