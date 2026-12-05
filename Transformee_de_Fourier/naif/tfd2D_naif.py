import cmath  # Importation du module cmath pour manipuler les nombres complexes utilisés dans la DFT.

"""Implémentation naïve de la transformée de Fourier discrète en 2D."""  # Documentation du module : implémentation naïve de la transformée de Fourier discrète en 2D.


def tfd2D_naif(image):  # Définition de la DFT 2D naïve sur une image.
   
    """Calcule la DFT 2D d'une image en parcourant toutes les fréquences spatiales."""
    nb_lignes = len(image)  # Nombre total de lignes de l'image.
    nb_colonnes = len(image[0])  # Nombre total de colonnes de l'image.
    spectre = []  # Initialisation de la liste qui va contenir le spectre 2D.
    for frequence_ligne in range(nb_lignes):  # Boucle sur chaque fréquence de ligne possible.
        ligne_spectre = []  # Initialisation de la ligne du spectre pour cette fréquence de ligne.
        for frequence_colonne in range(nb_colonnes):  # Boucle sur chaque fréquence de colonne possible.
            somme = 0  # Valeur initiale de la somme pour le coefficient spectral courant.
            for y in range(nb_lignes):  # Boucle sur chaque pixel de l'image.
                for x in range(nb_colonnes):  # Boucle sur chaque colonne du pixel courant.
                    angle = -2j * cmath.pi * ((frequence_ligne * y) / nb_lignes + (frequence_colonne * x) / nb_colonnes)  # Calcul de l'angle de phase pour la fréquence spatiale et la position du pixel.
                    somme += image[y][x] * cmath.exp(angle)  # Ajout de la contribution du pixel courant au coefficient spectral.
            ligne_spectre.append(somme)  # Enregistrement du coefficient spectral calculé dans la ligne du spectre.
        spectre.append(ligne_spectre)  # Ajout de la ligne spectrale complète au spectre 2D.

   
    return spectre


def itfd2D_naif(spectre):  # Définition de la transformée de Fourier inverse 2D naïve.
    
    """Reconstruit l'image à partir de son spectre 2D par transformée inverse."""
    nb_lignes = len(spectre)  # Nombre total de lignes du spectre.
    nb_colonnes = len(spectre[0])  # Nombre total de colonnes du spectre.
    image_retrouvee = []  # Initialisation de la liste qui contiendra l'image reconstruite.
    for y in range(nb_lignes):  # Boucle sur chaque ligne de l'image reconstruite.
        ligne_pixels = []  # Initialisation de la ligne de pixels reconstruits.
        for x in range(nb_colonnes):  # Boucle sur chaque colonne de l'image reconstruite.
            somme = 0  # Valeur initiale de la somme pour le pixel courant.
            for frequence_ligne in range(nb_lignes):  # Boucle sur chaque fréquence ligne du spectre.
                for frequence_colonne in range(nb_colonnes):  # Boucle sur chaque fréquence colonne du spectre.
                    angle = 2j * cmath.pi * ((frequence_ligne * y) / nb_lignes + (frequence_colonne * x) / nb_colonnes)  # Calcul de l'angle de phase inverse pour cette fréquence et cette position.
                    somme += spectre[frequence_ligne][frequence_colonne] * cmath.exp(angle)  # Ajout de la contribution du coefficient spectral au pixel reconstruit.
            ligne_pixels.append(somme / (nb_lignes * nb_colonnes))  # Normalisation du pixel reconstruit par le nombre total de pixels.
        image_retrouvee.append(ligne_pixels)  # Ajout de la ligne reconstruite à l'image finale.

    
    return image_retrouvee


image_de_test = [[1, 2], [3, 4]]  # Exemple de test pour vérifier la reconstruction de l'image. Définition d'une petite image de test 2x2.
spectre_de_test = tfd2D_naif(image_de_test)  # Calcul du spectre de Fourier de l'image de test.
print("tfd2D_naif :")  # Affichage du spectre calculé.
for rang in spectre_de_test:  # Boucle sur chaque ligne du spectre pour l'afficher.
    print(rang)  # Affichage de la ligne de coefficients spectrales.
retour_de_test = itfd2D_naif(spectre_de_test)  # Reconstruction de l'image à partir du spectre calculé.
print("\nitfd2D_naif :")  # Affichage du titre du signal reconstruit.
for rang in retour_de_test:  # Boucle sur chaque ligne de l'image reconstruite pour l'afficher.
    print([round(z.real, 5) for z in rang])  # Affichage des parties réelles arrondies du pixel reconstruits.
