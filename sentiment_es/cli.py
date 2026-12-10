"""Interfaz de línea de comandos del analizador de sentimientos."""

from __future__ import annotations

import argparse
import sys

from .analyzer import SentimentAnalyzer


def main() -> None:
    parser = argparse.ArgumentParser(description="Analiza el sentimiento de un texto en español.")
    parser.add_argument("texto", nargs="?", help="Texto a analizar")
    parser.add_argument("--file", help="Archivo de texto con un comentario por línea")
    args = parser.parse_args()

    analyzer = SentimentAnalyzer()

    if args.file:
        with open(args.file, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                result = analyzer.analyze(line)
                print(f"{result.label} (score: {result.score}) -> {line}")
        return

    if not args.texto:
        parser.print_help()
        sys.exit(1)

    result = analyzer.analyze(args.texto)
    print(f"{result.label} (score: {result.score})")


if __name__ == "__main__":
    main()
