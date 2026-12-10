"""API REST ligera (Flask) para exponer el analizador de sentimientos."""

from __future__ import annotations

from flask import Flask, jsonify, request

from .analyzer import SentimentAnalyzer

app = Flask(__name__)
analyzer = SentimentAnalyzer()


@app.post("/analizar")
def analizar():
    payload = request.get_json(silent=True) or {}
    texto = payload.get("texto", "")

    if not texto:
        return jsonify({"error": "El campo 'texto' es requerido"}), 400

    result = analyzer.analyze(texto)
    return jsonify({"texto": result.text, "sentimiento": result.label, "score": result.score})


@app.get("/salud")
def salud():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True)
