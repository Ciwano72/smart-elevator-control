
# Smart Elevator Control

## Projektbeschreibung

Dieses Projekt ist eine interaktive Simulation einer
intelligenten Aufzugsteuerung mit Python und Streamlit.

Ziel des Projekts ist es, praktische Kenntnisse in
Programmierung, Mechatronik und industrieller
Automatisierung zu erwerben und anzuwenden.

## Funktionen

- Steuerung eines Aufzugs mit fünf Stockwerken
- Schrittweise Simulation der Aufzugbewegung
- Automatische Simulation der Türsteuerung
- Anzeige des aktuellen Stockwerks
- Anzeige des Betriebsstatus
- Überwachung der simulierten Belastung
- Überlasterkennung bei mehr als 500 kg
- Simulation einer Motorstörung
- Automatische Sperrung der Fahrt bei Störungen

## Verwendete Technologien

- Python
- Streamlit
- HTML und CSS
- Git und GitHub
- Python Unittest

## Projektstruktur

- app.py: Benutzeroberfläche und Visualisierung
- controller.py: Steuerungslogik
- test_controller.py: Automatisierte Tests
- requirements.txt: Benötigte Bibliotheken
- .gitignore: Ausschluss lokaler Dateien

## Installation

```bash
pip install -r requirements.txt
```

## Anwendung starten

```bash
python -m streamlit run app.py
```

## Tests ausführen

```bash
python -m unittest test_controller -v
```

Die zehn automatisierten Unit-Tests für die
Bewegungslogik, Überlasterkennung und
Störungserkennung wurden erfolgreich ausgeführt.

## Lernziele

- Grundlagen der Steuerungstechnik
- Logische Bedingungen und Schleifen
- Simulation von Sensoren
- Fehlererkennung
- Modularisierung von Python-Code
- Softwaretests und Versionsverwaltung

## Motivation

Ich interessiere mich für Mechatronik, Technik
und industrielle Automatisierung. Mit diesem
Projekt möchte ich meine praktischen Kenntnisse
weiterentwickeln und mich auf eine technische
Ausbildung vorbereiten.

## Sicherheitshinweis

Dieses Projekt dient ausschließlich zu Lern- und
Demonstrationszwecken. Es ist keine reale oder
sicherheitszertifizierte Aufzugsteuerung.
