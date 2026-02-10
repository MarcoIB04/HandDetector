import cv2
from deteccion_manos import crear_camara, crear_detector_manos, leer_y_procesar, distancia_entre_puntos
from control_mouse import calcular_modos, actualizar_mouse
from dibujo_manos import dibujar_puntos_mano

def main(): #Función principal
    camara = crear_camara()
    manos = crear_detector_manos()

    while True:
        success, img, datos = leer_y_procesar(camara, manos) #Leer la imagen de la cámara y procesarla  
        if not success: #Si no se puede leer la imagen, salir del bucle
            break

        resultados, ancho, alto = datos #Obtener los resultados, el ancho y la altura de la imagen

        if resultados and resultados.multi_hand_landmarks:
            for mano in resultados.multi_hand_landmarks: #Para cada mano, obtener los puntos de la mano
                lm = mano.landmark #Obtener los puntos de la mano
                modo_apuntar, modo_click = calcular_modos(lm, ancho, alto, distancia_entre_puntos) #Calcular los modos de apuntar y clic
                actualizar_mouse(mano.landmark, ancho, alto, modo_apuntar, modo_click) #Actualizar el mouse
                dibujar_puntos_mano(img, mano, ancho, alto) #Dibujar los puntos de la mano

        cv2.imshow("Camara", img) #Mostrar la imagen de la cámara
        if cv2.waitKey(5) & 0xFF == 27: #Si se presiona la tecla ESC, salir del bucle
            break

    camara.release() #Cerrar la cámara
    cv2.destroyAllWindows() #Cerrar todas las ventanas

if __name__ == "__main__":
    main()