"""Servidor Flask para la aplicación de detección de emociones."""

from flask import Flask, render_template, request

from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/")
def render_index_page():
    """
    Renderiza la página principal de la aplicación.

    Returns:
        str: Plantilla HTML index.html renderizada.
    """
    return render_template("index.html")


@app.route("/emotionDetector")
def emotion_detector_route():
    """
    Endpoint que analiza emociones en el texto recibido por query string.

    Returns:
        str: Resultado formateado del análisis o mensaje de error.
    """
    text_to_analyze = request.args.get("textToAnalyze")
    response = emotion_detector(text_to_analyze)

    if response["dominant_emotion"] is None:
        return "¡Texto inválido! ¡Por favor intente otra vez!"

    return (
        "Para la frase provista, el sistema responde con: "
        f"'anger': {response['anger']}, "
        f"'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, "
        f"'joy': {response['joy']} y "
        f"'sadness': {response['sadness']}. "
        f"La emoción dominante es "
        f"<strong>{response['dominant_emotion']}</strong>."
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
