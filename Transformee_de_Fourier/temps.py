
import os
import random
import sys
import time  # Importation du module time pour mesurer le temps d'exécution.


dossier = os.path.dirname(os.path.abspath(__file__))  # Détermination du dossier contenant ce script.
sys.path.insert(0, os.path.join(dossier, "naif"))  # Ajout du sous-dossier naif dans le chemin de recherche Python.
sys.path.insert(0, os.path.join(dossier, "rapide"))  # Ajout du sous-dossier rapide dans le chemin de recherche Python.

from fft1D import fft1D, ifft1D  # Importation de la FFT 1D et de son inverse depuis le module rapide.
from fft2D import fft2D, ifft2D  # Importation de la FFT 2D et de son inverse depuis le module rapide.
from tfd1D_naif import tfd1D_naif  # Importation de la DFT 1D naïve depuis le module naif.
from tfd2D_naif import tfd2D_naif  # Importation de la DFT 2D naïve depuis le module naif.


def chrono(fonction, donnee, repetitions=1):  # Définition d'une fonction qui mesure le temps moyen d'exécution d'une fonction.
    """Temps moyen (en secondes) d'un appel de fonction(donnee)."""  # Documentation de la fonction : elle retourne le temps moyen d'un appel en secondes.
    debut = time.perf_counter()  # Capture du temps avant l'exécution.
    for _ in range(repetitions):  # Exécution répétée de la fonction selon le nombre de répétitions demandé.
        fonction(donnee)  # Appel de la fonction de calcul sur la donnée fournie.
    return (time.perf_counter() - debut) / repetitions  # Calcul du temps moyen sur toutes les répétitions.


def ecart_max(a, b):  # Définition d'une fonction qui mesure la différence maximale entre deux séquences.
    return max(abs(x - y) for x, y in zip(a, b))  # Retourne la plus grande différence absolue entre les éléments correspondants.


random.seed(0)  # Fixation de la graine aléatoire pour obtenir des résultats reproductibles.

print("\n7.1 Cohérence (1D)")  # Affichage du titre de la section de cohérence pour la transformée 1D.
print(f"{'N':>6} | {'naïve / rapide':>14} | {'inverse(directe)':>16}")  # Affichage du tableau des en-têtes de colonnes pour la cohérence 1D.
for n in [8, 256, 1024]:  # Boucle sur plusieurs tailles de signal pour comparer la méthode naïve et la FFT.
    s = [random.random() for _ in range(n)]  # Création d'un signal aléatoire de longueur n.
    e1 = ecart_max(tfd1D_naif(s), fft1D(s))  # Calcul de l'écart entre la DFT naïve et la FFT rapide.
    e2 = ecart_max(ifft1D(fft1D(s)), s)  # Calcul de l'écart entre le signal reconstruit et le signal d'origine.
    print(f"{n:>6} | {e1:>14.1e} | {e2:>16.1e}")  # Affichage de la taille et des écarts pour cette taille.

print("\n7.1 Cohérence (2D, 64x64)")  # Affichage du titre de la section de cohérence pour la transformée 2D.
image = [[random.random() for _ in range(64)] for _ in range(64)]  # Création d'une image aléatoire de taille 64 x 64.
a, b = fft2D(image), tfd2D_naif(image)  # Calcul de la FFT usuelle et de la DFT naïve sur la même image.
retour = ifft2D(a)  # Reconstruction de l'image à partir du spectre FFT.
e1 = max(abs(a[i][j] - b[i][j]) for i in range(64) for j in range(64))  # Calcul de l'écart maximal entre la FFT rapide et la DFT naïve.
e2 = max(abs(retour[i][j] - image[i][j]) for i in range(64) for j in range(64))  # Calcul de l'écart maximal entre l'image reconstruite et l'image initiale.
print(f"naïve / rapide : {e1:.1e}   inverse(directe) : {e2:.1e}")  # Affichage des écarts de cohérence pour la 2D.

print("\n7.2 Temps 1D")  # Affichage du titre de la section de temps pour la transformée 1D.
print(f"{'N':>6} | {'tfd1D_naif':>12} | {'fft1D':>10} | {'gain':>6}")  # Affichage des en-têtes du tableau de comparaison de temps 1D.
for n in [64, 256, 1024, 4096]:  # Boucle sur plusieurs tailles pour comparer le temps d'exécution 1D.
    s = [random.random() for _ in range(n)]  # Création d'un signal aléatoire pour la taille actuelle.
    t_naif = chrono(tfd1D_naif, s)  # Mesure du temps de calcul de la version naïve.
    t_fft = chrono(fft1D, s, repetitions=5)  # Mesure du temps de calcul de la version FFT rapide.
    print(f"{n:>6} | {t_naif:>10.4f} s | {t_fft:>8.5f} s | {t_naif / t_fft:>6.0f}")  # Affichage de la taille et du gain de performance obtenu.

print("\n7.2 Temps 2D")  # Affichage du titre de la section de temps pour la transformée 2D.
print(f"{'image':>7} | {'tfd2D_naif':>12} | {'fft2D':>10} | {'gain':>6}")  # Affichage des en-têtes du tableau de comparaison de temps 2D.
for n in [8, 16, 32, 64]:  # Boucle sur plusieurs tailles d'image pour comparer la performance 2D.
    image = [[random.random() for _ in range(n)] for _ in range(n)]  # Création d'une image aléatoire de taille n x n.
    t_naif = chrono(tfd2D_naif, image)  # Mesure du temps de calcul de la version naïve 2D.
    t_fft = chrono(fft2D, image, repetitions=3)  # Mesure du temps de calcul de la version FFT rapide 2D.
    print(f"{n:>3}x{n:<3} | {t_naif:>10.4f} s | {t_fft:>8.5f} s | {t_naif / t_fft:>6.0f}")  # Affichage de la taille et du gain de performance pour cette image.
