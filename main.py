import cv2
import mediapipe as mp
import numpy as np

mp_drawings = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands

# Filtros
def filtro_byn(roi):
    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

def filtro_rojo(roi):
    result = roi.copy()
    result[:, :, 0] = 0  # quitar azul
    result[:, :, 1] = 0  # quitar verde
    return result

def filtro_verde(roi):
    result = roi.copy()
    result[:, :, 0] = 0  # quitar azul
    result[:, :, 2] = 0  # quitar rojo
    return result

def filtro_azul(roi):
    result = roi.copy()
    result[:, :, 1] = 0  # quitar verde
    result[:, :, 2] = 0  # quitar rojo
    return result

def filtro_colores_invertidos(roi):
    return cv2.bitwise_not(roi)

def filtro_imagen_invertida(img):
    return cv2.flip(img, 0)

def filtro_distorsion(roi):
    return roi

filtros = {
    ord('1'): ("Blanco y Negro",      filtro_byn),
    ord('2'): ("Rojo",                filtro_rojo),
    ord('3'): ("Verde",               filtro_verde),
    ord('4'): ("Azul",                filtro_azul),
    ord('5'): ("Colores Invertidos",  filtro_colores_invertidos),
    ord('6'): ("Imagen Invertida",    filtro_imagen_invertida),
    ord('7'): ("Imagen Distorsionada",    filtro_distorsion),
}

filtro_actual = None
filtro_nombre = "Ninguno"

# --- Main ---
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Cannot open camera")
    exit()

with mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=2,
        min_detection_confidence=0.5) as hands:

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Can't receive frame. Exiting...")
            break

        image = cv2.flip(frame, 1)
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = hands.process(image_rgb)

        if results.multi_hand_landmarks:
            tips = []

            for hand_landmarks in results.multi_hand_landmarks:
                h, w, _ = image.shape

                thumb = hand_landmarks.landmark[4]
                index = hand_landmarks.landmark[8]

                thumb_pos = (int(thumb.x * w), int(thumb.y * h))
                index_pos = (int(index.x * w), int(index.y * h))

                tips.append((thumb_pos, index_pos))

            if len(tips) == 2:
                thumb0, index0 = tips[0]
                thumb1, index1 = tips[1]

                # Aplicar filtro si hay uno seleccionado
                if filtro_actual is not None:
                    pts = np.array([thumb0, thumb1, index1, index0], dtype=np.int32)

                    mask = np.zeros(image.shape[:2], dtype=np.uint8)
                    cv2.fillPoly(mask, [pts], 255)

                    # Aplicar filtro solo a la región del polígono
                    filtered = filtro_actual(image)
                    image = np.where(mask[:, :, np.newaxis] == 255, filtered, image)

        # Mostrar filtro activo en pantalla
        cv2.putText(image, f"Filtro: {filtro_nombre}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

        image_large = cv2.resize(image, (image.shape[1] * 2, image.shape[0] * 2))
        cv2.imshow('Window', image_large)

        # Capturar tecla
        key = cv2.waitKey(1)
        if key == ord('q'):
            break
        elif key in filtros:
            filtro_nombre, filtro_actual = filtros[key]
        elif key == ord('0'):   # 0 para quitar el filtro
            filtro_actual = None
            filtro_nombre = "Ninguno"

cap.release()   
cv2.destroyAllWindows()