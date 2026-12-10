from sentiment_es.analyzer import SentimentAnalyzer


def test_positive_sentence():
    analyzer = SentimentAnalyzer()
    result = analyzer.analyze("El servicio fue excelente y muy rapido")
    assert result.label == "positivo"
    assert result.score > 0


def test_negative_sentence():
    analyzer = SentimentAnalyzer()
    result = analyzer.analyze("El producto llego defectuoso y el soporte fue pesimo")
    assert result.label == "negativo"
    assert result.score < 0


def test_negation_flips_polarity():
    analyzer = SentimentAnalyzer()
    positive = analyzer.analyze("me gusto el servicio")
    negated = analyzer.analyze("no me gusto el servicio")
    assert positive.score > 0
    assert negated.score < 0


def test_neutral_sentence():
    analyzer = SentimentAnalyzer()
    result = analyzer.analyze("el paquete llego el martes por la tarde")
    assert result.label == "neutro"
