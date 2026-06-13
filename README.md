# Detector de Emociones - Watson NLP & Flask

Este proyecto es una aplicación web basada en **Flask** que utiliza el servicio **Watson NLP** de IBM para analizar las emociones expresadas en un texto. La aplicación proporciona una interfaz web simple donde el usuario puede ingresar texto y recibir un desglose de las emociones detectadas junto con la emoción dominante.

## Características

- **Análisis de Emociones**: Evalúa el texto para detectar las siguientes emociones:
  - Ira (*anger*)
  - Asco (*disgust*)
  - Miedo (*fear*)
  - Alegría (*joy*)
  - Tristeza (*sadness*)
- **Emoción Dominante**: Identifica automáticamente la emoción predominante basada en los puntajes devueltos por la API de IBM Watson.
- **Interfaz Web Interactiva**: Un front-end minimalista y fácil de usar construido con plantillas HTML y Flask.
- **Pruebas Unitarias**: Suite de pruebas con `unittest` para verificar el correcto funcionamiento del análisis de emociones con diferentes casos de prueba.

## Estructura del Proyecto

```text
proyecto-python/
│
├── EmotionDetection/                  # Módulo con la lógica del detector
│   ├── __init__.py                    # Inicializador del paquete
│   └── emotion_detection.py           # Conexión con Watson NLP API
│
├── templates/                         # Plantillas HTML para la aplicación Flask
│   └── index.html                     # Interfaz web principal
│
├── requirements.txt                   # Dependencias de Python
├── server.py                          # Servidor Flask principal y endpoints
├── test_emotion_detection.py          # Pruebas unitarias
└── README.md                          # Este archivo
```

## Requisitos Previos

Asegúrate de tener instalado Python en tu sistema (versión 3.7 o superior recomendada).

## Instalación y Configuración

1. **Clona o descarga este repositorio** en tu máquina local.
2. **Navega al directorio del proyecto**:
   ```bash
   cd proyecto-python
   ```
3. **Instala las dependencias requeridas**:
   Se recomienda usar un entorno virtual (`venv`):
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En macOS/Linux:
   source venv/bin/activate
   
   pip install -r requirements.txt
   ```

## Ejecución de la Aplicación

Para iniciar el servidor local de desarrollo de Flask:

```bash
python server.py
```

Una vez que el servidor se esté ejecutando, abre tu navegador web y accede a:
[http://localhost:5000](http://localhost:5000)

### Uso de la API directamente
También puedes consumir el endpoint de análisis directamente enviando una petición HTTP GET a:
`http://localhost:5000/emotionDetector?textToAnalyze=Tu+frase+a+analizar`

## Ejecución de las Pruebas Unitarias

Para validar que la detección de emociones funcione correctamente con los casos de prueba provistos, ejecuta el siguiente comando:

```bash
python test_emotion_detection.py
```
