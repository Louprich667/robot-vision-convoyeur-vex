# Système robotique intégré : détection et manipulation d'objets sur convoyeur

Projet ISIB (HE2B, Bruxelles), avril 2025, réalisé par **Youssef Lourich** sous la supervision de Jonathan Derrien.

Une caméra pilote tout le système :
- le **moteur pas à pas du convoyeur ne démarre que si la caméra détecte l'objet cible** (un engrenage) ; un autre objet posé sur le tapis ne déclenche rien ;
- les **moteurs du bras VEX ne s'activent que lorsque la caméra voit l'objet arriver à la position de saisie** ; le bras le saisit alors et le dépose dans un bac.

Le **Raspberry Pi** est le cerveau : la caméra lui envoie les **coordonnées (x, y) de l'objet**, et il fait tourner le **moteur pas à pas** jusqu'à ce que l'objet atteigne les coordonnées de saisie, puis déclenche le bras. La vision est faite en **Python / OpenCV**.

🎥 **Démonstration vidéo** : https://lnkd.in/p/emzvCMWK
📓 **Notebook d'analyse** : [`notebook/Robot_Vision_VEX_analyse.ipynb`](notebook/Robot_Vision_VEX_analyse.ipynb)
📄 **Rapport** : [`rapport/rapport_systeme_robotique.pdf`](rapport/rapport_systeme_robotique.pdf)

![Démonstration](images/demo.gif)

*Extrait de la démonstration : l'engrenage arrive sous le bras, le tapis s'arrête, le bras le saisit et le dépose dans le bac. Vidéo complète : [`images/demo.mp4`](images/demo.mp4).*

## Fonctionnement

```
ATTENTE ──objet cible détecté──▶ TRANSPORT ──objet à la position de saisie──▶ SAISIE ──objet saisi──▶ DÉPOSE ──▶ ATTENTE
(tapis arrêté)                  (moteur pas à pas actif)                      (tapis arrêté,           (rotation vers le bac,
                                                                               moteurs du bras actifs)   ouverture de la pince)
```

1. La caméra surveille le tapis. Tant que l'objet cible n'est pas détecté, aucun moteur ne tourne.
2. Objet cible détecté : le moteur pas à pas du convoyeur démarre.
3. La caméra envoie en continu les coordonnées de l'objet au Raspberry Pi, qui fait avancer le moteur pas à pas tant que l'objet n'a pas atteint les coordonnées cibles (boucle fermée). À la cible, le tapis s'arrête et les moteurs du bras s'activent.
4. Le bras descend, ferme la pince, se relève, pivote et dépose l'objet, puis le système revient en attente.

| Détection des contours | Classement par aire (rouge = gros, bleu = petit) |
|---|---|
| ![](images/detection_contours.png) | ![](images/detection_taille.png) |

## Contenu du dépôt

```
src/detection.py   détection OpenCV (recadrage, seuillage, contours, classement par aire)
src/conveyor.py    marche / arrêt du convoyeur depuis le Raspberry Pi (GPIO 17)
src/bras_vex.py    séquence de saisie et de dépose du bras VEX (VEXcode Python)
notebook/          analyse pas à pas, exécutée sur les images du banc
images/            photos, captures et vidéo de démonstration
rapport/           rapport complet (PDF)
```

## Résultats

- Rapport : environ **95 % de détections correctes** et **90 % de saisies réussies** sur le banc.
- Notebook, image du banc : le code retrouve les 4 écrous et isole le seul gros. Le résultat reste correct pour un seuil de 75 à 95.
- Notebook, vidéo : un objet non ciblé (pince coupante) ne déclenche pas le tapis. L'engrenage est suivi image par image : le tapis démarre 0,4 s après sa pose, l'arrête à la position de saisie (± 1,5 px), et le cycle complet dure environ 6,5 s.

## Lancer le notebook

```bash
pip install -r requirements.txt
jupyter notebook notebook/Robot_Vision_VEX_analyse.ipynb
```

## Technologies

Python · OpenCV · NumPy · Raspberry Pi (RPi.GPIO) · moteur pas à pas · VEX Robotics (VEXcode Python) · Agile
