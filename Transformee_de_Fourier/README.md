# Transformée de Fourier discrète (DFT/FFT) en Python pur

Projet éducatif réalisé sans aucune bibliothèque externe (pas de NumPy, pas de SciPy).

Implémentations 1D et 2D avec :
- Version **naïve** (O(N²) en 1D, O(M²N²) en 2D)
- Version **rapide** (FFT Cooley-Tukey radix-2 récursive)
- Transformées **inverses** incluses + normalisation correcte

## Fichiers

- `naif/tfd1D_naif.py` → DFT 1D naïve + inverse
- `rapide/fft1D.py` → FFT 1D rapide + inverse
- `naif/tfd2D_naif.py` → DFT 2D naïve + inverse
- `rapide/fft2D.py` → FFT 2D rapide (séparabilité) + inverse
- `temps.py` → script de comparaison de cohérence et de performance

Chaque fichier contient un exemple exécutable.

## Exemple (image 2×2 : [[1, 2], [3, 4]])

Coefficients 2D (naïve et rapide donnent le même résultat) :
[(10+0j), (-2+0j)] [(-4+0j), (0+0j)]

Reconstruction inverse (parties réelles) :
[[1.0, 2.0], [3.0, 4.0]]

## Notes
- La version rapide nécessite une taille qui soit une puissance de 2.
- Le code est entièrement écrit en Python standard, ce qui le rend idéal pour comprendre le fonctionnement interne de la FFT.

## Utilisation

```bash
python3 temps.py
```

Ou directement sur un module :

```bash
python3 rapide/fft2D.py
