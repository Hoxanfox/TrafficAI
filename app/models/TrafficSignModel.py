import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import os

class TrafficSignModel:
    def __init__(self):
        # Ruta absoluta o relativa a tu modelo .h5
        # Asegúrate de colocar tu archivo .h5 en: app/static/ai_weights/
        base_path = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(base_path, '../static/ai_weights/modelo_trafico.h5')
        
        print(f"Cargando modelo desde: {model_path}...")
        try:
            self.model = load_model(model_path)
            print("¡Modelo cargado exitosamente!")
        except Exception as e:
            print(f"ERROR al cargar el modelo: {e}")
            self.model = None

        # Diccionario de etiquetas GTSRB (German Traffic Sign Recognition Benchmark)
        self.classes = {
            0: 'Límite velocidad (20km/h)',
            1: 'Límite velocidad (30km/h)',
            2: 'Límite velocidad (50km/h)',
            3: 'Límite velocidad (60km/h)',
            4: 'Límite velocidad (70km/h)',
            5: 'Límite velocidad (80km/h)',
            6: 'Fin límite (80km/h)',
            7: 'Límite velocidad (100km/h)',
            8: 'Límite velocidad (120km/h)',
            9: 'Prohibido adelantar',
            10: 'Prohibido adelantar (camiones)',
            11: 'Intersección con prioridad',
            12: 'Calzada con prioridad',
            13: 'Ceda el paso',
            14: 'Stop (Alto)',
            15: 'Prohibido vehículos',
            16: 'Prohibido camiones',
            17: 'Prohibido paso',
            18: 'Peligro general',
            19: 'Curva peligrosa a izquierda',
            20: 'Curva peligrosa a derecha',
            21: 'Curvas peligrosas (izq)',
            22: 'Suelo irregular',
            23: 'Pavimento deslizante',
            24: 'Carretera estrecha (der)',
            25: 'Obras en la vía',
            26: 'Semáforo',
            27: 'Peatones',
            28: 'Niños cruzando',
            29: 'Cruce de ciclistas',
            30: 'Hielo/Nieve',
            31: 'Cruce de animales salvajes',
            32: 'Fin de límites velocidad/adelantamiento',
            33: 'Giro a la derecha obligatorio',
            34: 'Giro a la izquierda obligatorio',
            35: 'Recto obligatorio',
            36: 'Recto o derecha obligatorio',
            37: 'Recto o izquierda obligatorio',
            38: 'Paso obligatorio derecha',
            39: 'Paso obligatorio izquierda',
            40: 'Rotonda obligatoria',
            41: 'Fin prohibición adelantar',
            42: 'Fin prohibición adelantar (camiones)'
        }

    def predecir(self, image_path):
        if self.model is None:
            return "Error: Modelo no cargado", "0%"

        try:
            # 1. Cargar imagen y redimensionar (Ajusta target_size a como entrenaste: 30x30 o 32x32)
            img = image.load_img(image_path, target_size=(30, 30))
            
            # 2. Convertir a array
            img_array = image.img_to_array(img)
            
            # 3. Expandir dimensiones (para crear el batch: 1, 30, 30, 3)
            img_array = np.expand_dims(img_array, axis=0)
            
            # 4. Normalizar (Si entrenaste dividiendo por 255, hazlo aquí también)
            img_array = img_array / 255.0

            # 5. Predicción
            predictions = self.model.predict(img_array)
            class_id = np.argmax(predictions)
            confidence = np.max(predictions)

            label = self.classes.get(class_id, "Desconocido")
            confidence_str = f"{confidence * 100:.2f}%"

            return label, confidence_str

        except Exception as e:
            print(f"Error durante la predicción: {e}")
            return "Error en procesamiento", "0%"