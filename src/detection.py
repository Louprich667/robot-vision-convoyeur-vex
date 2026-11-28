"""Détection des écrous sur le convoyeur par vision (OpenCV).

Chaîne de traitement :
    image webcam -> recadrage sur le convoyeur -> niveaux de gris -> seuillage
    -> contours -> boîte englobante + aire -> classe « gros » / « petit » / bruit

Le convoyeur est sombre et les écrous sont clairs : un simple seuillage suffit
à les séparer du fond. L'aire du contour permet ensuite de distinguer les
gros écrous des petits.
"""
import cv2

# Zone du convoyeur dans l'image de la webcam (lignes, colonnes), réglée sur le banc
ZONE_CONVOYEUR = (slice(209, 327), slice(137, 280))

SEUIL_GRIS = 80          # niveau de gris séparant les écrous (clairs) du tapis (sombre)
AIRE_BRUIT = 100         # en dessous : bruit, ignoré
AIRE_GROS = 400          # au-dessus : gros écrou

ROUGE, BLEU, VERT = (0, 0, 255), (255, 0, 0), (0, 255, 0)


def recadrer_convoyeur(frame, zone=ZONE_CONVOYEUR):
    """Garde uniquement la zone du convoyeur (supprime le décor autour)."""
    return frame[zone]


def classer(aire, aire_bruit=AIRE_BRUIT, aire_gros=AIRE_GROS):
    """Classe un objet selon l'aire de son contour (en pixels)."""
    if aire > aire_gros:
        return "gros"
    if aire > aire_bruit:
        return "petit"
    return "bruit"


def detecter_objets(image, seuil=SEUIL_GRIS, aire_bruit=AIRE_BRUIT, aire_gros=AIRE_GROS, dessiner=True):
    """Détecte les objets clairs sur fond sombre.

    Retourne (image_annotée, liste de dict x, y, w, h, cx, cy, aire, classe).
    Les objets classés « bruit » ne sont pas renvoyés.
    """
    sortie = image.copy()
    gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, binaire = cv2.threshold(gris, seuil, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(binaire, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    objets = []
    for cnt in contours:
        aire = cv2.contourArea(cnt)
        classe = classer(aire, aire_bruit, aire_gros)
        if classe == "bruit":
            continue
        x, y, w, h = cv2.boundingRect(cnt)
        objets.append(dict(x=x, y=y, w=w, h=h, cx=x + w // 2, cy=y + h // 2, aire=aire, classe=classe))
        if dessiner:
            couleur = ROUGE if classe == "gros" else BLEU
            cv2.rectangle(sortie, (x, y), (x + w, y + h), couleur, 2)
            cv2.putText(sortie, f"{aire:.0f}", (x, max(y - 4, 10)), cv2.FONT_HERSHEY_SIMPLEX, 0.45, VERT, 1)

    objets.sort(key=lambda o: o["x"])
    return sortie, objets, binaire


def boucle_temps_reel(source=0, convoyeur=None):
    """Boucle webcam : détecte, affiche, et arrête le tapis quand un gros écrou est vu."""
    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        raise RuntimeError("Impossible d'ouvrir le flux vidéo.")
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            zone = recadrer_convoyeur(frame)
            annotee, objets, _ = detecter_objets(zone)
            if convoyeur is not None and any(o["classe"] == "gros" for o in objets):
                convoyeur.turn_off()          # le bras peut saisir l'objet
            cv2.imshow("Detection en temps reel", annotee)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    boucle_temps_reel()
