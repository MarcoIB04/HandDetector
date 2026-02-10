import cv2

def dibujar_puntos_mano(img, mano, ancho, alto): #Función para dibujar los puntos de la mano
    for id, lm in enumerate(mano.landmark):
        cx, cy = int(lm.x * ancho), int(lm.y * alto) #Calcular la posición del punto en la imagen
        if id in [4, 8, 12, 16, 20]: #Si el id es 4, 8, 12, 16 o 20, dibujar el punto
            cv2.circle(img, (cx, cy), 8, (255, 255, 0), cv2.FILLED) #Dibujar el punto