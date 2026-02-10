import cv2
import mediapipe as mp
from config import get_config

# Cargar configuración desde JSON
config = get_config()

MIN_DETECTION_CONFIDENCE = config["min_detection_confidence"] #Confianza mínima para la detección de manos
MIN_TRACKING_CONFIDENCE = config["min_tracking_confidence"] #Confianza mínima para el seguimiento de manos

CAM_INDEX = config["camara"]["index"] #Índice de la cámara
CAM_WIDTH = config["camara"]["width"] #Ancho de la cámara
CAM_HEIGHT = config["camara"]["height"] #Altura de la cámara

mpManos = mp.solutions.hands #Detector de manos
mpDibujar = mp.solutions.drawing_utils #Dibujar las manos

def crear_camara(): #Función para crear la cámara
    camara = cv2.VideoCapture(CAM_INDEX) #Crear la cámara
    camara.set(cv2.CAP_PROP_FRAME_WIDTH, CAM_WIDTH) #Establecer el ancho de la cámara       
    camara.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_HEIGHT) #Establecer la altura de la cámara
    return camara

def crear_detector_manos(): #Función para crear el detector de manos    
    return mpManos.Hands(
        static_image_mode=False, #Modo estático
        max_num_hands=1, #Máximo de manos
        min_detection_confidence=MIN_DETECTION_CONFIDENCE, #Confianza mínima para la detección de manos
        min_tracking_confidence=MIN_TRACKING_CONFIDENCE, #Confianza mínima para el seguimiento de manos
    )

def leer_y_procesar(camara, manos):
    success, img = camara.read() #Leer la imagen de la cámara
    if not success: #Si no se puede leer la imagen, retornar False
        return False, None, None
    img = cv2.flip(img, 1) #Voltear la imagen
    alto, ancho, _ = img.shape #Obtener el alto, ancho y profundidad de la imagen
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB) #Convertir la imagen a RGB
    resultados = manos.process(imgRGB) #Procesar la imagen con el detector de manos
    return True, img, (resultados, ancho, alto) #Retornar True, la imagen y los resultados

def distancia_entre_puntos(p1, p2, ancho, alto): #Función para calcular la distancia entre dos puntos
    x1, y1 = int(p1.x * ancho), int(p1.y * alto) #Calcular la distancia entre dos puntos
    x2, y2 = int(p2.x * ancho), int(p2.y * alto) #Calcular la distancia entre dos puntos
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 #Retornar la distancia entre dos puntos