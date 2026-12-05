# Projet Outils Mathématiques : Transformée de Fourier discrète (TFD/FFT)

Projet réalisé en binôme dans le cadre du cours **Outils Mathématiques** (Licence 3 Mathématiques-Informatique, Université Bourgogne Europe, Dijon).

Implémentation en Python pur, sans NumPy ni SciPy, de la transformée de Fourier discrète en 1D et 2D :

- une version **naïve** (calcul direct, O(N²) en 1D)
- une version **rapide** (FFT Cooley-Tukey radix-2 récursive, O(N log N) en 1D)
- les transformées **inverses** correspondantes
- un script de comparaison de cohérence et de performance entre les deux approches

## Contenu

```
Projet_Outils_Mathematiques/
├── Rapport_TFD_FFT_BIRSEN_BOUAIA.pdf   # rapport du projet
└── Transformee_de_Fourier/
    ├── naif/        # TFD 1D et 2D naïves + inverses
    ├── rapide/      # FFT 1D et 2D + inverses
    ├── temps.py     # comparaison naïf / rapide
    └── README.md    # détails techniques et exemples
```

## Utilisation

```bash
cd Transformee_de_Fourier
python3 temps.py
```

Chaque module contient aussi un exemple exécutable. Les détails sont dans [Transformee_de_Fourier/README.md](Transformee_de_Fourier/README.md).

## Auteurs

- **Ceren Birsen**
- **Zineddine Bouaia**

Encadrant : Jean-Luc Baril
