import cv2
import numpy as np
# valorGauss: Numeros impares para las matrices sino dara error
valorGauss = 3
valorKernel= 3

# Image
# Sintaxis: imageOriginal = cv2.imread('nombre de la imagen')
imageOriginal=cv2.imread('monedas.jpg')

# Conversion escala grises
# Sintaxis: escalaGrises=cv2.cvtColor(imageOriginal,cv2.COLOR_BGR2GRAY)
escalaGrises=cv2.cvtColor(imageOriginal,cv2.COLOR_BGR2GRAY)

# Modelado de gaussianBlur (Parametros: Imagen, y la config del desenfoqueGaussiano)
# Sintaxis: desenfoqueGaussiano= cv2.GaussianBlur(imagen con escala de grises,(valorGauss,valorKernel),0 por defecto)
desenfoqueGaussiano= cv2.GaussianBlur(escalaGrises,(valorGauss,valorKernel),0)

# Teoria de Canny: Val max: 255 Val min: 0
# Sinntaxis: canny=cv2.canny(image,threhold1,threhold2)
canny=cv2.Canny(desenfoqueGaussiano,60,100)

# Uso de Numpy:
# Sintaxis (kernel) : kernel=np.ones((valorKernel,valorKernel),np.uint8)
# Sintaxis (cierre) : cierre = cv2.morphologyEx (canny, cv2.MORPH_CLOSE, kernel)
# Sintaxis (findcontours): contorno, jerarquia = cv2.findContours(umbral,cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)
kernel=np.ones((valorKernel,valorKernel),np.uint8)
cierre = cv2.morphologyEx (canny, cv2.MORPH_CLOSE, kernel)
contorno, jerarquia = cv2.findContours(cierre.copy(),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)


# Mostrar resultados:
print("Monedas encontradas:{}".format(len(contorno)))
cv2.drawContours(imageOriginal,contorno,-1, (230, 0, 18),2)

cv2.imshow("Modelado de Gauss",desenfoqueGaussiano)
cv2.imshow("Modelado con Canny",canny)
cv2.imshow("Resultado",imageOriginal)
cv2.waitKey(0)
