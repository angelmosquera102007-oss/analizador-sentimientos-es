# Analizador de Sentimientos ES

Herramienta de procesamiento de lenguaje natural para clasificar el sentimiento (positivo, negativo o neutro) de textos en espanol. Incluye una interfaz de linea de comandos y una API REST ligera, pensada para integrarse facilmente en otros proyectos.

## Motivacion

La mayoria de librerias de analisis de sentimiento listas para usar estan entrenadas en ingles y rinden mal en espanol, sobre todo con modismos regionales. Este proyecto implementa un enfoque basado en lexico (lexicon-based) en espanol, con negacion, intensificadores y normalizacion de texto, sin depender de modelos pesados ni de conexion a internet.

## Caracteristicas

- Clasificacion en tres categorias: positivo, negativo, neutro, con un puntaje numerico de polaridad.
- Manejo de negaciones ("no me gusto" invierte la polaridad de "gusto").
- Intensificadores y atenuadores ("muy bueno" pesa mas que "bueno").
- Normalizacion de texto: minusculas, acentos, signos de puntuacion repetidos.
- Lexico de palabras en espanol editable (`sentiment_es/data/lexicon_es.json`), facil de ampliar.
- CLI para analizar texto o archivos completos.
- API REST con Flask para analizar texto desde otras aplicaciones.
- Suite de pruebas unitarias con `pytest`.

## Instalacion

```bash
git clone https://github.com/angelmosquera102007-oss/analizador-sentimientos-es.git
cd analizador-sentimientos-es
python -m venv venv
source venv/bin/activate   # En Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Uso por linea de comandos

```bash
python -m sentiment_es.cli "El servicio fue excelente y muy rapido"
# -> positivo (score: 0.75)

python -m sentiment_es.cli --file comentarios.txt
```

## Uso como API

```bash
python -m sentiment_es.api
```

Luego:

```bash
curl -X POST http://localhost:5000/analizar \
  -H "Content-Type: application/json" \
  -d '{"texto": "No me gusto nada la atencion"}'
```

Respuesta:

```json
{
  "texto": "No me gusto nada la atencion",
  "sentimiento": "negativo",
  "score": -0.3
}
```

## Uso como libreria

```python
from sentiment_es.analyzer import SentimentAnalyzer

analyzer = SentimentAnalyzer()
resultado = analyzer.analyze("El producto llego tarde pero el soporte fue excelente")
print(resultado.label, resultado.score)
```

## Estructura del proyecto

```
sentiment_es/
├── __init__.py
├── analyzer.py       # Logica principal de analisis
├── preprocessing.py  # Normalizacion y tokenizacion de texto
├── cli.py            # Interfaz de linea de comandos
├── api.py            # API REST con Flask
└── data/
    └── lexicon_es.json  # Lexico de palabras con polaridad
tests/
└── test_analyzer.py
```

## Pruebas

```bash
pytest
```

## Limitaciones conocidas

- El lexico cubre un vocabulario general; textos muy tecnicos o con jerga local pueden necesitar ampliar `lexicon_es.json`.
- No distingue sarcasmo ni ironia.
- Pensado para frases y comentarios cortos, no para documentos extensos.

## Licencia

MIT — ver [LICENSE](LICENSE).
