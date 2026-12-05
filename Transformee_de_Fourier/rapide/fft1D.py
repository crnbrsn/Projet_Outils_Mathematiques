
import cmath

"""Implémentation rapide de la transformée de Fourier en 1D avec l'algorithme FFT."""


def fft1D(signal):  # Définition de la FFT 1D récursive basée sur le principe de Cooley-Tukey.
    
    """Applique la FFT en divisant récursivement le signal en sous-séquences paires et impaires."""
    taille = len(signal)  # Récupération de la taille du signal.
    if taille & (taille - 1) != 0:
        raise ValueError("la taille doit être une puissance de 2")
    if taille <= 1:  # Cas de base : un signal vide ou d'une seule valeur ne nécessite pas de calcul supplémentaire.
        return signal  # Retour direct du signal lorsqu'il est déjà de taille 0 ou 1.

    spectre_pairs = fft1D(signal[0::2])  # Division du signal en composantes paires
    spectre_impairs = fft1D(signal[1::2])  # Division du signal en composantes impaires.

    spectre = [0] * taille  # Création d'une liste vide de la bonne taille pour contenir le spectre final.
    for k in range(taille // 2):  # Boucle sur les indices de la moitié du spectre.
        facteur = cmath.exp(-2j * cmath.pi * k / taille) * spectre_impairs[k]  # Calcul du facteur de rotation du terme de fréquence pour la partie impaire.
        spectre[k] = spectre_pairs[k] + facteur  # Calcul de la partie basse fréquence du spectre.
        spectre[k + taille // 2] = spectre_pairs[k] - facteur  # Calcul de la partie haute fréquence du spectre.

    
    return spectre


def ifft1D(spectre):  # Définition de la transformée de Fourier inverse 1D.
   
    """Calcule la transformée de Fourier inverse en utilisant la structure récursive symétrique."""
    taille = len(spectre)  # Récupération de la taille du spectre.
    if taille & (taille - 1) != 0:
        raise ValueError("la taille doit être une puissance de 2")
    if taille <= 1:  # Cas de base : si le spectre est vide ou d'une seule valeur, on le retourne directement.
        return spectre  # Retour direct du spectre.

    retour_pairs = ifft1D(spectre[0::2])  # Division du spectre en composantes paires
    retour_impairs = ifft1D(spectre[1::2])  # Division du spectre en composantes impaires.

    signal_retrouve = [0] * taille  # Création d'une liste vide pour stocker le signal reconstruit.
    for k in range(taille // 2):  # Boucle sur les indices de la moitié du signal.
        facteur = cmath.exp(2j * cmath.pi * k / taille) * retour_impairs[k]  # Le signe de l'exponentielle est inversé pour la transformée inverse.
        signal_retrouve[k] = retour_pairs[k] + facteur  # Calcul de la partie basse fréquence du signal reconstruit.
        signal_retrouve[k + taille // 2] = retour_pairs[k] - facteur  # Calcul de la partie haute fréquence du signal reconstruit.

    return [valeur / 2 for valeur in signal_retrouve]  # Division par 2 pour normaliser correctement la transformée inverse.


valeurs_de_test = [1, 2, 3, 4, 5, 6, 7, 8]  # Exemple de test pour valider la FFT et la transformée inverse. Définition d'un signal de test de longueur 8.
spectre_de_test = fft1D(valeurs_de_test)  # Calcul du spectre FFT du signal de test.
print("fft1D :", spectre_de_test)  # Affichage du spectre obtenu.
retour_de_test = ifft1D(spectre_de_test)  # Reconstruction du signal initial à partir de son spectre.
print("ifft1D :", [round(z.real, 5) for z in retour_de_test])  # Affichage du signal reconstruit avec une précision limitée.
