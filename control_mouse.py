import pyautogui
from config import get_config

# Cargar configuración desde JSON
config = get_config()

SUAVIZADO_ANT = config["suavizado_ant"]
SUAVIZADO_ACT = config["suavizado_act"]
MARGEN = config["margen"]
UMBRAL_GESTO = config["umbral_gesto"]

# Si quieres parametrizarlo también, añade "id_indice" al JSON
ID_INDICE = 8

anchoPantalla, altoPantalla = pyautogui.size()#Tamaño de la pantalla
xPrev, yPrev = pyautogui.position()#Posición del mouse
click_activo = False#Estado del clic

def calcular_modos(lm, ancho, alto, distancia_entre_puntos):
    dist_pulgar_medio = distancia_entre_puntos(lm[4], lm[12], ancho, alto)
    dist_pulgar_anular = distancia_entre_puntos(lm[4], lm[16], ancho, alto)
    modo_apuntar = dist_pulgar_medio < UMBRAL_GESTO #Si la distancia entre el pulgar y el medio es menor al umbral de gesto, se activa el modo de apuntar
    modo_click = dist_pulgar_anular < UMBRAL_GESTO #Si la distancia entre el pulgar y el anular es menor al umbral de gesto, se activa el modo de clic
    return modo_apuntar, modo_click

def actualizar_mouse(lm_mano, ancho, alto, modo_apuntar, modo_click):
    global xPrev, yPrev, click_activo

    for id, lm in enumerate(lm_mano):
        if modo_apuntar and id == ID_INDICE: #Si el modo de apuntar está activo y el índice es el 8, se activa el modo de apuntar
            # Clamp con margen
            xNorm = min(max(lm.x, MARGEN), 1 - MARGEN)
            yNorm = min(max(lm.y, MARGEN), 1 - MARGEN)

            # Reescalar zona activa a la pantalla
            xPantalla = ((xNorm - MARGEN) / (1 - 2 * MARGEN)) * anchoPantalla
            yPantalla = (yNorm - MARGEN) / (1 - 2 * MARGEN) * altoPantalla

            # Suavizado del movimiento
            xSuave = int(SUAVIZADO_ANT * xPrev + SUAVIZADO_ACT * xPantalla)
            ySuave = int(SUAVIZADO_ANT * yPrev + SUAVIZADO_ACT * yPantalla)

            pyautogui.moveTo(xSuave, ySuave)
            xPrev, yPrev = xSuave, ySuave

        # Control de clic
        if modo_click and not click_activo:
            pyautogui.click()
            click_activo = True
        if not modo_click and click_activo:
            click_activo = False