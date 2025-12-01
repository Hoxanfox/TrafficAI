from flask import Blueprint, render_template, request, current_app
from werkzeug.utils import secure_filename
import os
from app.models.traffic_model import TrafficSignModel

# Definir el Blueprint
home_bp = Blueprint('home', __name__)

# Instanciar el modelo UNA SOLA VEZ al iniciar la app
# Esto evita cargarlo en cada petición, lo cual sería muy lento.
traffic_model = TrafficSignModel()

@home_bp.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    confidence = None
    img_url = None

    if request.method == 'POST':
        if 'file' not in request.files:
            return render_template('index.html', error="No se subió ningún archivo")
        
        file = request.files['file']
        
        if file.filename == '':
            return render_template('index.html', error="Nombre de archivo vacío")

        if file:
            # Guardar archivo de forma segura
            filename = secure_filename(file.filename)
            upload_folder = os.path.join(current_app.root_path, 'static/uploads')
            
            # Crear carpeta si no existe
            os.makedirs(upload_folder, exist_ok=True)
            
            filepath = os.path.join(upload_folder, filename)
            file.save(filepath)

            # --- LLAMADA AL MODELO MVC ---
            prediction, confidence = traffic_model.predecir(filepath)
            
            # Ruta relativa para mostrar en HTML
            img_url = f"static/uploads/{filename}"

    return render_template('index.html', 
                         prediction=prediction, 
                         confidence=confidence, 
                         img_url=img_url)