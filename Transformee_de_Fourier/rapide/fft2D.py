import cmath  # Importation du module cmath pour les calculs complexes.
from fft1D import fft1D, ifft1D  # Importation de la FFT 1D et de son inverse depuis le module local fft1D.

"""Implémentation rapide de la transformée de Fourier en 2D basée sur la FFT 1D."""  # Documentation du module : implémentation rapide de la transformée de Fourier en 2D basée sur la FFT 1D.


def fft2D(image):  # Définition de la FFT 2D qui applique une FFT sur chaque ligne puis sur chaque colonne.
    """Applique une FFT 1D sur chaque ligne, puis sur chaque colonne."""  # Documentation de la fonction : elle applique une FFT 1D sur chaque ligne, puis sur chaque colonne.
    apres_lignes = [fft1D(rang) for rang in image]  # Calcul de la FFT de chaque ligne de l'image.
    nb_lignes = len(apres_lignes)  # Nombre de lignes de l'image transformée.
    nb_colonnes = len(apres_lignes[0])  # Nombre de colonnes de l'image transformée.
    spectre = []  # Création de la liste qui contiendra le spectre 2D.
    for j in range(nb_colonnes):  # Boucle sur chaque colonne pour appliquer une FFT sur la dimension verticale.
        colonne = [apres_lignes[i][j] for i in range(nb_lignes)]  # On récupère la colonne j pour appliquer une FFT 1D sur la dimension verticale.
        colonne_spectre = fft1D(colonne)  # Calcul de la FFT de cette colonne.
        for i in range(nb_lignes):  # Boucle sur chaque ligne pour remplir la colonne dans le spectre final.
            if j == 0:  # Création de la structure de liste lors du premier passage sur la colonne.
                spectre.append([0] * nb_colonnes)  # Initialisation de la ligne i avec une liste vide de longueur nb_colonnes.
            spectre[i][j] = colonne_spectre[i]  # Stockage du coefficient spectral de la colonne dans la position correspondante.

    return spectre 


def ifft2D(spectre):  # Définition de la transformée de Fourier inverse 2D.
    """Reconstitue l'image initiale à partir du spectre 2D par transformée inverse."""  # Documentation de la fonction : elle reconstitue l'image initiale à partir du spectre 2D par transformée inverse.
    nb_lignes = len(spectre)  # Nombre de lignes du spectre.
    nb_colonnes = len(spectre[0])  # Nombre de colonnes du spectre.
    apres_colonnes = []  # Initialisation de la liste qui contiendra les colonnes transformées.
    for j in range(nb_colonnes):  # Boucle sur chaque colonne pour appliquer l'inverse sur la dimension verticale.
        colonne = [spectre[i][j] for i in range(nb_lignes)]  # On applique la transformée inverse sur chaque colonne.
        colonne_retour = ifft1D(colonne)  # Calcul de la transformée inverse 1D de la colonne.
        for i in range(nb_lignes):  # Boucle sur chaque ligne pour réécrire la colonne reconstruite.
            if j == 0:  # Initialisation de la structure lorsque la première colonne est traitée.
                apres_colonnes.append([0] * nb_colonnes)  # Création de la ligne de sortie correspondante.
            apres_colonnes[i][j] = colonne_retour[i]  # Stockage du résultat de l'inverse de la colonne dans la matrice intermédiaire.
    image_retrouvee = [ifft1D(rang) for rang in apres_colonnes]  # Application de la transformée inverse 1D sur chaque ligne de la matrice intermédiaire.

    return image_retrouvee  


image_de_test = [[1, 2], [3, 4]]  # Exemple de test pour valider la FFT 2D et son inverse. Définition d'une petite image de test 2x2.
spectre_de_test = fft2D(image_de_test)  # Calcul du spectre FFT 2D de l'image de test.
retour_de_test = ifft2D(spectre_de_test)  # Reconstruction de l'image à partir du spectre calculé.
print("\nfft2D :")  # Affichage du spectre 2D.
for rang in spectre_de_test:  # Boucle sur chaque ligne du spectre pour l'afficher.
    print(rang)  # Affichage d'une ligne du spectre.
print("\nifft2D :")  # Affichage du résultat de la transformée inverse.
for rang in retour_de_test:  # Boucle sur chaque ligne de l'image reconstruite pour l'afficher.
    print([round(z.real, 5) for z in rang])  # Affichage des pixels reconstruits avec une précision limitée.
