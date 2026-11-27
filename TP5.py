
import cv2

# Charger l'image
image = cv2.imread("image.jpg")

if image is not None:

    # Convertir l'image en niveaux de gris
    gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Detecter les contours avec Canny
    contours = cv2.Canny(gris, 100, 200)

    # Afficher le resultat
    cv2.imshow("Contours", contours)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

else:
    print("Image introuvable")
