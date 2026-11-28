# Système robotique intégré : détection et manipulation d'objets sur convoyeur

Projet ISIB (HE2B, Bruxelles), avril 2025, réalisé par **Youssef Lourich** sous la supervision de Jonathan Derrien.

Un convoyeur amène des écrous sous une caméra. Un programme **Python / OpenCV** les détecte et distingue les gros des petits. Un **bras robotique VEX** saisit l'objet et le dépose sur un **robot mobile VEX**. Le moteur du convoyeur est commandé par un relais depuis un **Raspberry Pi**.

🎥 **Démonstration vidéo** : https://lnkd.in/p/emzvCMWK
📓 **Notebook d'analyse** : [`notebook/Robot_Vision_VEX_analyse.ipynb`](notebook/Robot_Vision_VEX_analyse.ipynb)
📄 **Rapport** : [`rapport/rapport_systeme_robotique.pdf`](rapport/rapport_systeme_robotique.pdf)

![Système final](images/systeme_final_2.png)

## Fonctionnement

1. Le convoyeur avance et amène l'objet sous la caméra.
2. L'image est recadrée sur le tapis, convertie en niveaux de gris puis seuillée.
3. Les contours donnent la position et l'aire de chaque objet : < 100 px = bruit, 100 à 400 px = petit écrou, > 400 px = gros écrou.
4. Quand un gros écrou est détecté, le relais arrête le tapis.
5. Le bras VEX descend, ferme la pince, pivote vers le robot mobile et dépose l'objet.

| Détection des contours | Classement par aire (rouge = gros, bleu = petit) |
|---|---|
| ![](images/detection_contours.png) | ![](images/detection_taille.png) |

## Contenu du dépôt

```
src/detection.py   détection OpenCV (recadrage, seuillage, contours, classement par aire)
src/conveyor.py    commande du convoyeur par relais (Raspberry Pi, GPIO 17)
src/bras_vex.py    séquence de saisie et de dépose du bras VEX (VEXcode Python)
notebook/          analyse pas à pas, exécutée sur les images du banc
images/            photos et captures du système
rapport/           rapport complet (PDF)
```

## Résultats

- Rapport : environ **95 % de détections correctes** et **90 % de saisies réussies** sur le banc.
- Notebook : sur l'image du banc, le code retrouve les 4 écrous et isole le seul gros. Le résultat reste correct pour un seuil de 75 à 95.

## Lancer le notebook

```bash
pip install -r requirements.txt
jupyter notebook notebook/Robot_Vision_VEX_analyse.ipynb
```

## Technologies

Python · OpenCV · NumPy · Raspberry Pi (RPi.GPIO, relais) · VEX Robotics (VEXcode Python) · Agile
