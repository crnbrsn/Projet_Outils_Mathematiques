
import cmath

"""Implémentation naïve de la transformée de Fourier discrète en 1D."""  # 



def tfd1D_naif(signal): # Définition de la transformée de Fourier discrète 1D naïve.
    """Calcule la DFT 1D d'un signal en appliquant la formule directe."""  # Documentation de la fonction : elle calcule la DFT 1D en appliquant la formule directe
    taille = len(signal)# Initialisation de la liste qui contiendra le spectre  # Récupération de la taille du signal.
    
    spectre = [] # Boucle sur chaque fréquence possible du signal
    for frequence in range(taille):
        
        somme = 0 # Somme sur tous les indices du signal pour chaque composante fréquentielle.
        for indice in range(taille):  # Boucle sur chaque échantillon du signal pour calculer le terme de la somme.
            angle = -2j * cmath.pi * frequence * indice / taille  # Calcul de l'angle de phase associé à la fréquence et à l'indice courant
            
            somme += signal[indice] * cmath.exp(angle) # Ajout de la contribution de cet échantillon au spectre.
        spectre.append(somme)  # Enregistrement du coefficient spectral pour cette fréquence.

    
    return spectre


def itfd1D_naif(spectre):  # Définition de la transformée de Fourier inverse 1D naïve.
   
    """Reconstruit le signal original à partir de son spectre par transformée inverse."""
    taille = len(spectre)  # Récupération de la taille du spectre.
    signal_retrouve = []  # Initialisation de la liste qui contiendra le signal reconstruit.
    for indice in range(taille):  # Boucle sur chaque indice du signal reconstruit.
        somme = 0  # On recombine les composantes fréquentielles pour retrouver le signal temporel.
        for frequence in range(taille):  # Boucle sur chaque fréquence du spectre pour accumuler les contributions.
            angle = 2j * cmath.pi * frequence * indice / taille  # Calcul de l'angle de phase inverse correspondant à cette fréquence et à cet indice.
            somme += spectre[frequence] * cmath.exp(angle)  # Ajout de la contribution de cette fréquence dans la reconstruction.
        signal_retrouve.append(somme / taille)  # Division par la taille pour normaliser l'inverse.

    return signal_retrouve  # Retour du signal reconstruit.


valeurs_de_test = [1, 2, 3, 4 ]  # Exemple de test pour vérifier le comportement de la fonction de transformée. Définition d'un signal de test simple.
spectre_de_test = tfd1D_naif(valeurs_de_test)  # Calcul du spectre du signal de test.
print("tfd1D_naif :", spectre_de_test)  # Affichage du spectre calculé.
retour_de_test = itfd1D_naif(spectre_de_test)  # Reconstruction du signal à partir du spectre de test.
print("itfd1D_naif :", [round(z.real, 5) for z in retour_de_test])  # Affichage du signal reconstruit avec une précision limitée.
