# Librerias
# Para videos trabaja con matrices y Numpy es experto en ello

import cv2 as cv
import numpy as np

# Funciones (Envia como parametro los "puntos")
# Puntos sera los contornos que se encuentre en la imagen

def ordenarPuntos(puntos):

    # Concatena matrices:
    # AL ultimo se transforma en lista, to list()
    n_puntos=np.concatenate(puntos[0],puntos[1],puntos[2],puntos[3]).tolist()

    # Coordenadas: En la imagen actuara un plano cartesiano, las x y las Y, absisas y coordenadas
    # Sorted: Ordena los puntos, usado en la camara
    # key=lamba: es una funcion que sabra el programa que deseas ordenar
    # n_puntos[1] : Es el parametro que te pide lambda para que pueda ordenar lo que le das.
    y_order=sorted(n_puntos,key=lambda: n_puntos[1])
    x1_order = y_order[0:2]
    x1_order = sorted(x1_order,key=lambda x1_order:x1_order[0])
    x2_order = y_order[2:4] #→ 2 hasta (4-1) = 3
    x2_order = sorted(x2_order,key=lambda x2_order:x2_order[0])

    return {x1_order[0],x1_order[1],x2_order[0],x2_order[1]}

def alineamiento(image, ancho, alto):
    imagen_alineada = None
    grises = cv.cvtColor(image,cv.COLOR_BGR2GRAY)
    tipoUmbral,umbral = cv.threshold(grises,150,255,cv.THRESH_BINARY)
    cv.imshow("Umbral",umbral)
    contorno = cv.findContours(umbral,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
    contorno=sorted(contorno,key=cv.contourArea,reverse=True)[:1]

    #La variable c recorrera todos los contornos
    for c in contorno:
        #Sintaxis: epsilon = 0.01*cv.arcLength(curve,closed)
        #aproximacion= cv.approxPolyDP(c,epsilon,closed)
        #perspectiva = cv.getPerspectiveTransform(src,dst)
        epsilon = 0.01*cv.arcLength(c,True)
        aproximacion = cv.approxPolyDP(c, epsilon, True)

        if len(aproximacion)==4:
            puntos=ordenarPuntos(aproximacion)
            puntos1=np.float32(puntos) #→ Convierte las matrices a numeros
            puntos2=np.float32([[0,0],[ancho,0],[0,alto],[ancho,alto]])
            perspectiva = cv.getPerspectiveTransform(puntos1, puntos2)
            imagen_alineada=cv.warPerspective(image,perspectiva,(ancho,alto))

    return imagen_alineada

capturarVideo = cv.videoCapture(0)

#Comprobar si la camara esta prendida
while True:
    tipoCamara,camara=capturarVideo.read()
    if tipoCamara==False:
        break

    # Calculo del area del trabajo :
        # Relacion de aspecto = Ancho/Alto
        # El valor sera una referencia
        # ejemplo : ReAspecto =10.5/14.8 =0,70
        # Si tengo de ancho de trabajo de 480px por formula sera rs=ancho/alto donde rs=(0,170) → 0,70=480/alto alto=480/0,70=677px
        # Ancho = 480px
        # Alto  = 677px
    imagen_A6 = alineamiento(camara,ancho=480,alto=677)
    if imagen_A6 is not None:
        puntos=[]
        #Escala de grises
        imagenGrises = cv.cvtColor(imagen_A6, cv.COLOR_BGR2GRAY)
        #Efecto Gaussiano:
        blur=cv.GaussianBlur(imagenGrises,(5,5),1)
        _,umbral2=cv.threshold(blur,0,255,cv.THRESH_OTSU+cv.THRESH_BINARY_INV)
        cv.imshow("Umbral",umbral2)
        contorno2=cv.findContours(umbral2,cv.RETR_EXTERNAL,cv.CHAIN_APPOX_SIMPLE)[0]
        cv.drawContours(imagen_A6,contorno2,-1,(255,0,0),2)
        suma1=0.0
        suma2=0.0

        #Momentos
        for c_2 in contorno2:
            area =cv.contoursArea(c_2)
            momentos = cv.moments(c_2)
            # Se usa para ubicar el centro
            if(momentos["m00"]==0):
                momentos["m00"]=1.0

            x=int(momentos["m10"]/momentos["m00"])
            y=int(momentos["m01"]/momentos["m00"])

            # Averigurar que tipoo de moneda es
            # Se necesita saber las medidas de cada moneda 20 centimos 9088px
            # Conversion de mm a pixeles = (mm*ancho en cm)/ancho en pixeles

            #Moneda de 20 centimos
            if area<9300 and area>8000:
                font=cv.FONT_HERSHEY_SIMPLEX
                # Muestra el texto encima de la image
                # Sintaxis: cv.putText(image,text,org(referencia del lugar donde aparecera el mensaje),fontFace,fontScale(0 a 1 , 1 es letra grande),color)
                cv.putText(imagen_A6,"20 centimos",(x,y),font,0.75,(0,255,0),2)
                suma1=suma1+0.2


            #Moneda de 10 centimos : 7220px
            if area<7800 and area>6500:
                font=cv.FONT_HERSHEY_SIMPLEX
                # Muestra el texto encima de la image
                # Sintaxis: cv.putText(image,text,org(referencia del lugar donde aparecera el mensaje),fontFace,fontScale(0 a 1 , 1 es letra grande),color)
                cv.putText(imagen_A6,"10 centimos",(x,y),font,0.75,(0,255,0),2)
                suma2=suma2+0.1

        total=suma1+suma2
        print("La sumatorio total en centimos es"+total)
        cv.imshow("Imagen_A6",imagen_A6)
        cv.imshow("Umbral",camara)
    if cv.waitKey(1)==ord("1"):
        break
capturarVideo.release()
cv.destroyAllWindows()
