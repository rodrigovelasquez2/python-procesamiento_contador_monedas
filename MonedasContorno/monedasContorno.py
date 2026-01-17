"""
#Importar el OPEN CV:
import cv2
print("La version del OPEN CV2 ES: "+cv2.__version__)
"""

#Open cv
import cv2

# Conversion a Escala de grises
# nombre de la imagen local
imagen=cv2.imread('contorno.jpg')
grises=cv2.cvtColor(imagen,cv2.COLOR_BGR2GRAY)

# Conversion a Umbral simple
# Max umbral: 255
# Parametros, escala de grises, valMinimo y valMaximo
variableFicticia,umbral= cv2.threshold(grises,100,255,cv2.THRESH_BINARY)

# Encontrar Contornos

# Dibujar los contornos:
# Pide la imagen original, el contorno es de findContours
# El 1 muestra solo un contorno el -1 muestra todos los contornos
cv2.drawContours (imagen,contorno, -1, (251, 63, 52), 3)

# Mostrar
cv2.imshow('Imagen original',imagen)                                                          #→ usar coma para concatenar
# cv2.imshow('Imagen con escala de grises',grises)
# cv2.imshow('Imagen con umbral',umbral)
# print(f"Tipo de umbral {variableFicticia}")

#→ (0) para imagen estatica (1) para videos o camara web
cv2.waitKey(0)

#→ Destruye todas las ventanas abiertas
cv2.destroyAllWindows()




