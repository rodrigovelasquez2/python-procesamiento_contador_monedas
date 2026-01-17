import cv2 as cv

#Variables:
#Sirve para abrir el video de la camara
# 0 busca una camara propia de la pc
# 1 para camaras externas como camaras de seguridad
capturarVideo=cv.VideoCapture(0)

#Si no me reconoce la camara de video
if not capturarVideo.isOpened():
    print("No se encontro una camara")
    exit()

#Cuando se detecte la camara arrojara True
while True:

    # Captura el video a travez de dos variables
    tipocamara,camara=capturarVideo.read()

    # Convierte el video a escala de grises
    grises=cv.cvtColor(camara,cv.COLOR_BGR2GRAY)

    # Muestra la camara en pantalla
    cv.imshow("En vivo",grises)

    # la letra q para cerrar la ventana
    # 0 es para continuo
    # 1 es para multimedia
    if cv.waitKey(1) ==ord("q"):
     break

capturarVideo.release();

# Cierra todas las ventanas
cv.destroyAllWindons();