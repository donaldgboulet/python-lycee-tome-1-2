# Python au lycée – Lernpfad (Band 1 & 2)

Strukturierter Lernpfad in Python auf Grundlage der Bücher **„Python au lycée"** (Band 1 und 2) von Arnaud Bodin:
von den Grundlagen über Algorithmen und objektorientierte Programmierung bis zu den ersten Data-Science-Projekten.

**Ziel:** zum Studienbeginn (Data Science, Hochschule Darmstadt, Herbst 2027) solide Programmierkenntnisse
und ein Portfolio aus über 20 abgeschlossenen Projekten.

## Fortschritt

| Teil | Inhalt | Status |
|---|---|---|
| Band 1 – Kap. 1–2 | Erste Schritte, Turtle-Grafik | ✅ |
| Band 1 – Kap. 3–5 | Bedingungen, Funktionen, Arithmetik & `while`-Schleife | ✅ |
| Band 1 – Kap. 6 | Zeichenketten – Textanalyse | 🔄 Aktivitäten 1–3 abgeschlossen |
| Band 1 – Kap. 7–13 | Listen, Statistik & Datenvisualisierung, Dateien, Binärsystem | ⏳ |
| Band 1 – Kap. 14–23 | 10 Projekte (Parrondo-Paradoxon, Markdown-Viewer, L-Systeme, Game of Life, Bitcoin …) | ⏳ |
| Band 2 – Kap. 1–12 | Mathematik mit Python, OOP, Rekursion, Sortieren & Komplexität, Parallelrechnen | ⏳ |
| Band 2 – Kap. 13–23 | 11 Projekte (Automaten, Kryptographie, Mandelbrot-Menge, Sudoku, Big Data …) | ⏳ |
| Danach | NumPy, Pandas, scikit-learn | ⏳ |

## Bereits umgesetzt (Auswahl)

- **Arithmetik:** Primzahltests (`est_premier`), Fermat-Zahlen, Laufzeitvergleich mit `timeit`
- **Zeichenketten:** Hamming-Distanz, Verlan & Palindrome, „Latin-cochon", DNA-Sequenzanalyse
- **Turtle-Grafik:** Sierpiński-Dreieck, Multiplikationstabelle, mehrere Turtles
- **Eigene Projekte:** Notenumrechner, Geometrie-Rechner
- **Computer Vision:** Hand- und Fingererkennung mit OpenCV und MediaPipe

## Aufbau

```
Python au lycée– tome 1/
├── Fondamentaux/      Code zu den Kapiteln von Band 1
├── projet/            Eigene Projekte
└── livre-python1.pdf
Python au lycée– tome 2/
├── Cours/             Code zu den Kapiteln von Band 2 (geplant)
├── Projets/           Projekte aus Band 2 (geplant)
└── livre-python2.pdf
computer_vision/       Hand- und Fingererkennung (OpenCV, MediaPipe)
Ressources/            Ergänzende Literatur
GUIDE_GIT_THONNY.md    Arbeitsablauf mit Thonny und Git
PLAN.md                Detaillierter Lern- und Zeitplan
```

## Ausführen

Voraussetzung: Python 3 (empfohlene Entwicklungsumgebung: [Thonny](https://thonny.org)).

```bash
python "Python au lycée– tome 1/Fondamentaux/chapitre_6_Chaines_de_caracteres.py"
```

Für die Computer-Vision-Skripte:

```bash
pip install opencv-python mediapipe numpy matplotlib
```

## Quellen

- Arnaud Bodin, *Python au lycée*, Band 1 & 2 (Exo7)
- Gérard Swinnen, *Apprendre à programmer avec Python 3*

## Autor

Donald Gboulet · [GitHub-Profil](https://github.com/donaldgboulet)
