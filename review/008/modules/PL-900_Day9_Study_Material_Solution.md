# Agenten verwalten: Überwachung und Auswertung

*Wiederholung aus Modul 8: Ein Agent antwortet aus Wissen, handelt mit Tools und wird in Kanälen veröffentlicht.*

Die Veröffentlichung eines Agenten ist der Anfang, nicht das Ende. Zwei Fragen begleiten jeden Agenten in die
Produktion:

- **Wird er genutzt, und hilft er?** Das ist die **Überwachung von Nutzung und Akzeptanz**: was in echten Gesprächen
  passiert.
- **Gibt er die richtigen Antworten?** Das ist die **Auswertung** (evaluation): den Agenten vor und nach jeder Änderung
  mit einem vorbereiteten Satz von Fragen testen.

| | Überwachung | Auswertung |
|---|---|---|
| Betrachtet | Echte Gespräche mit echten Benutzern | Testfragen, die Sie vorbereiten |
| Wann | Laufend, nach der Veröffentlichung | Vor der Veröffentlichung und nach jeder Änderung |
| Beantwortet | Wie viele ihn nutzen, wie oft er die Anfrage löst, wo Benutzer aufgeben, wonach sie fragen | Ob Antworten richtig, fundiert und sicher sind und die richtigen Tools nutzen |
| Wo in Copilot Studio | Die Seite **Überwachen** (Monitor) des Agenten | Die Seite **Bewertung** (Evaluation) des Agenten |

## Nutzung und Akzeptanz von Agenten überwachen

### Die Seite Überwachen

Jeder Agent hat eine Seite **Überwachen** mit Analysen seiner echten Gespräche
(Analyseübersicht):

| Bereich | Was er zeigt |
|---|---|
| Zusammenfassung | Eine KI-erzeugte Zusammenfassung der wichtigsten Erkenntnisse |
| Übersicht | Sitzungen, Benutzerfragen und der Gesamttrend |
| Effektivität | Wie Gespräche enden: gelöst, an einen Menschen eskaliert oder abgebrochen |
| Satisfaction (Zufriedenheit) | Reaktionen der Benutzer und Ergebnisse der Zufriedenheitsumfrage, sofern eine Umfrage eingerichtet ist |
| Use (Nutzung) | Welche Wissensquellen und Tools der Agent genutzt hat |
| Themen | Die Hauptthemen, nach denen Benutzer fragen, von der KI gruppiert |

Wichtige Begriffe:

- **Sitzung** (session): ein Gespräch. Ein Gespräch endet nach 30 Minuten Inaktivität.
- **Sitzungsergebnis** (session outcome): gelöst (`Resolved`, der Benutzer hat erhalten, was er brauchte), eskaliert
  (`Escalated`, an einen Menschen übergeben) oder abgebrochen (`Abandoned`, der Benutzer hat ohne Ergebnis aufgehört).
- **Aktive Benutzer:** täglich und monatlich aktive Benutzer; nur sichtbar, wenn der Agent eine Anmeldung verlangt, weil
  der Agent wissen muss, wer der Benutzer ist.
- **Benutzerdefinierte Metriken (Vorschau):** bis zu drei eigene Kennzahlen, in natürlicher Sprache definiert
  (Effektivität des Agenten verbessern).

Fakten zum Merken (Stand: 2026-12-20):

- Überwachungsdaten werden bis zu 360 Tage aufbewahrt; Sitzungsdetails und Transkripte für die letzten 28 Tage.
- Allgemeine Kennzahlen werden innerhalb von etwa zwei Stunden aktualisiert; KI-basierte Kennzahlen wie Themen und
  Stimmung täglich oder wöchentlich.
- Gespräche aus dem Testbereich werden nicht gezählt.
- Der Besitzer des Agenten kann jemandem mit der Rolle Analytics Viewer **Lesezugriff** auf die Seite Überwachen geben, freigegeben für einzelne Benutzer, nicht für Gruppen; zum Lesen
  von Transkripten ist zusätzlich die Sicherheitsrolle Bot Transcript Viewer nötig.

### Gesprächstranskripte

**Transkripte** sind der vollständige Text der Gespräche. Sie zeigen genau, was Benutzer gefragt und wie der Agent
geantwortet hat, was hilft, wenn eine Kennzahl falsch aussieht. Sie können sie auf der Seite Überwachen als CSV-Datei
herunterladen; dafür ist die Rolle Bot Transcript Viewer nötig, die nur Administratoren vergeben können (Transkripte herunterladen).

### Tiefere Telemetrie mit Application Insights

Für eine detailliertere technische Überwachung kann ein Agent seine Telemetrie an **Azure Application Insights** senden,
wo Administratoren sie abfragen und Dashboards bauen
(Telemetrie mit Application Insights erfassen).

### Akzeptanz über viele Agenten hinweg

Einen Agenten zu überwachen reicht nicht, wenn ein Unternehmen Dutzende hat. Das **Copilot Agent Kit** (im PL-900-Training
Copilot Studio Kit genannt) ist ein separat installiertes Toolkit, dessen **Agenteninventar** (agent inventory)
Administratoren einen mandantenweiten Überblick über alle benutzerdefinierten Agenten gibt: wann sie erstellt wurden, ob
sie veröffentlicht sind und welche Funktionen sie nutzen
(Übersicht über das Copilot Agent Kit,
Learn: Nutzung und Akzeptanz von Agenten überwachen).

### Die Zahlen lesen

| Was Sie sehen | Was es bedeuten kann | Was zu tun ist |
|---|---|---|
| Viele abgebrochene Sitzungen zu einem Thema | Der Agent kann diese Art von Frage nicht beantworten | Eine Wissensquelle oder ein Tool dafür hinzufügen |
| Hohe Eskalationsrate | Benutzer brauchen für viele Anfragen einen Menschen | Die Transkripte prüfen; Antworten für die häufigen Fälle ergänzen |
| Ein neues Thema erscheint | Benutzer fragen nach etwas Neuem | Entscheiden, ob der Agent es abdecken soll |
| Wenige aktive Benutzer nach dem Start | Der Agent ist nicht bekannt oder nicht nützlich | Ihn in Teams bewerben, Benutzer um Feedback bitten |

**Praxisbeispiel:** Ein IT-Helpdesk-Agent ist seit einem Monat live. Die Seite Überwachen zeigt 4.000 Sitzungen, davon
70% gelöst, 10% eskaliert und 20% abgebrochen. Die Themen zeigen, dass die meisten abgebrochenen Sitzungen die
Druckereinrichtung betreffen. Die Transkripte zeigen, dass die Druckeranleitung nicht im Wissen des Agenten ist. Der
Ersteller fügt die Anleitung hinzu, veröffentlicht erneut, und im nächsten Monat sinkt der Anteil der Abbrüche.

## Agentauswertung

Die **Agentauswertung** (agent evaluation) ist das automatisierte, wiederholbare Testen eines Agenten. Statt Fragen
einzeln in den Testbereich zu tippen, bauen Sie einmal einen Satz von Testfragen und führen ihn bei jeder Änderung des
Agenten aus
(Informationen zur Agentauswertung).

### Testfälle und Testsätze

- Ein **Testfall** (test case) ist eine Frage oder ein kurzes Gespräch, optional mit einer **erwarteten Antwort**.
- Ein **Testsatz** (test set) ist eine Gruppe von Testfällen; ein Testsatz für die Auswertung einzelner Antworten
  enthält bis zu 100.
- Sie können Testfälle mit KI aus Beschreibung, Anweisungen oder Wissen des Agenten **generieren**, aus einer CSV-Datei
  **importieren**, aus dem Testbereich übernehmen oder selbst **schreiben**
  (Einen Testsatz erstellen).

### Testmethoden

Jeder Testsatz kann eine oder mehrere **Testmethoden** (test methods, graders) nutzen, die entscheiden, ob eine Antwort
besteht
(Auswertungsmethoden):

| Testmethode | Wie sie bewertet | Braucht eine erwartete Antwort |
|---|---|---|
| Antwortqualität (Standard) | Ein KI-Bewerter beurteilt Relevanz, Fundiertheit, Vollständigkeit und Enthaltung (ob der Agent eine Antwort versucht hat) | Nein |
| Inhaltssicherheit | Prüft auf schädliche Inhalte wie Hass, sexuelle Inhalte, Gewalt und Selbstverletzung | Nein |
| Bedeutungsübereinstimmung | Bedeutet die Antwort dasselbe wie die erwartete Antwort? | Ja |
| Textübereinstimmung | Wie ähnlich ist der Wortlaut der erwarteten Antwort? | Ja |
| Exakte Übereinstimmung | Ist die Antwort Zeichen für Zeichen identisch? | Ja |
| Schlüsselwortabgleich | Enthält die Antwort einige oder alle erwarteten Schlüsselwörter? | Schlüsselwörter |
| Toolverwendung | Hat der Agent das erwartete Tool oder Thema genutzt? | Das erwartete Tool |
| Benutzerdefiniert | Eigene Bewertungsanweisungen und Bezeichnungen | Hängt von Ihren Anweisungen ab |

### Ergebnisse

Wenn Sie eine Auswertung ausführen, erhält jeder Testfall **Bestanden**, **Nicht bestanden**, **Ungültig** (zum Beispiel,
weil die Methode eine erwartete Antwort braucht, die fehlt) oder **Fehler**, und der Testsatz erhält eine
**Bestehensquote** (pass rate). Für jeden Fall sehen Sie die erwartete und die tatsächliche Antwort, die Begründung,
welches Wissen, welche Themen und Tools genutzt wurden, und das Transkript. Wenn Sie **zwei Ausführungen nebeneinander**
stellen, sehen Sie, welche Fälle sich verbessert oder verschlechtert haben, und Sie können die Ergebnisse als CSV
exportieren
(Auswertungen ausführen und Ergebnisse ansehen).

Fakten zum Merken (Stand: 2026-12-20): Auswertungen laufen als der angemeldete Ersteller, der Agent sieht also, was
dieser Ersteller sehen darf; Ergebnisse werden 89 Tage aufbewahrt, sofern sie nicht exportiert werden; Auswertungen
lassen sich auch über APIs, Konnektoren oder Power Automate starten, zum Beispiel als Schritt in einer
Bereitstellungspipeline. Es läuft immer nur ein Testsatz gleichzeitig, und nur der Ersteller, der eine Ausführung
gestartet hat, sieht die vollständigen Antworten des Agenten; andere Ersteller sehen den Status und die Bewertungen.

**Ablehnungen testen:** Wenn das richtige Verhalten eine Ablehnung ist (zum Beispiel „Ich kann keine Rechtsberatung
geben“), kann die Antwortqualität die Ablehnung als verbesserungsbedürftig markieren, weil die Enthaltung prüft, ob der
Agent eine Antwort versucht hat. Microsoft empfiehlt eine **benutzerdefinierte** Testmethode, deren Anweisungen die
erwartete Ablehnung festlegen.

### Warum die Auswertung wichtig ist

Sprachmodelle antworten nicht immer gleich, und eine kleine Änderung (eine neue Wissensquelle, eine umformulierte
Anweisung) kann Antworten zerstören, die gestern funktioniert haben. Die Auswertung macht aus „beim Ausprobieren schien es
in Ordnung“ eine messbare Bestehensquote.

**Praxisbeispiel:** Ein HR-Agent beantwortet Fragen zu Sozialleistungen. Die Erstellerin baut einen Testsatz aus 60 echten
Fragen von Mitarbeitenden mit erwarteten Antworten und nutzt Antwortqualität und Bedeutungsübereinstimmung. Ausgangswert
der Bestehensquote: 88%. Nach dem Hinzufügen des neuen Leistungsleitfadens für 2027 führt sie den Testsatz erneut aus.
Die Bestehensquote sinkt auf 80%, und der Vergleich der Ausführungen zeigt, dass Fragen zur Zahnversicherung jetzt aus
dem alten Leitfaden beantwortet werden. Die Erstellerin entfernt die veraltete Datei, führt den Test erneut aus, erreicht
92% und veröffentlicht.

***Prüfungsfalle***
> Der **Testbereich** (test pane) dient dazu, den Agenten beim Bauen von Hand auszuprobieren. Die **Auswertung** ist
> wiederholbares, automatisiertes Testen mit Testsätzen und Testmethoden. Die **Überwachung** betrachtet echte Benutzer
> nach der Veröffentlichung. Erkennen Sie, wonach ein Szenario fragt.

## Der Lebenszyklus eines Agenten

Das PL-900-Training von Microsoft beschreibt die Entwicklung eines Agenten als Zyklus
(Learn: Entwicklungsprozess eines Agenten):

1. **Vorstellen und entwerfen:** der Anwendungsfall, die benötigten Daten, welche Aktionen eine menschliche Genehmigung
   brauchen und wie Erfolg gemessen wird.
2. **Bauen:** den Agenten beschreiben, Anweisungen schreiben, Wissen, Tools und Themen hinzufügen, im Testbereich testen.
3. **Auswerten:** einen Testsatz bauen und eine Ausgangs-Bestehensquote festhalten.
4. **Bereitstellen:** veröffentlichen, oft zuerst für eine kleine Pilotgruppe, und den Agenten mit Pipelines zwischen
   Umgebungen verschieben.
5. **Überwachen und verbessern:** Ergebnisse und Themen beobachten, Transkripte lesen, nach jeder Änderung die
   Auswertungen erneut ausführen.

*Wiederholung aus Modul 3: Pipelines verschieben Lösungen, einschließlich Agenten, von der Entwicklung über den Test in
die Produktion.*

## Praktische Übungen

Optionale, empfohlene Übungen.

| Übung | Was Sie tun | Voraussetzungen laut Seite |
|---|---|---|
| Microsoft Learn: Nutzung und Akzeptanz von Agenten überwachen | Die offizielle Einheit zur Agentenanalyse lesen | Kostenlose Leseeinheit |
| Einen Testsatz erstellen für einen Agenten der Testversion | Für den Agenten aus Modul 8 schnell einen Satz Testfragen generieren, ihn ausführen und die Ergebnisse lesen | Zugriff auf Copilot Studio mit mindestens Bearbeitungsrechten für den Agenten |

> Kostenhinweis: Üben Sie nur in einer Copilot Studio-Testversion und löschen Sie Testagenten, wenn Sie fertig sind.

## Wichtige Konzepte zur Wiederholung

- **Überwachung und Auswertung:** Die Überwachung betrachtet echte Gespräche nach der Veröffentlichung; die Auswertung
  testet vorbereitete Fragen vor und nach Änderungen.
- **Seite Überwachen:** Zusammenfassung, Übersicht, Effektivität, Satisfaction, Use, Themen; Daten bis zu 360 Tage,
  Transkripte 28 Tage; der Testbereich wird nicht gezählt.
- **Sitzungsergebnisse:** gelöst, eskaliert, abgebrochen; Sitzungen enden nach 30 Minuten Inaktivität.
- **Aktive Benutzer:** nur, wenn sich Benutzer anmelden müssen.
- **Zugriff:** Rolle Analytics Viewer für Lesezugriff auf Analysen; Rolle Bot Transcript Viewer für Transkripte.
- **Application Insights:** detaillierte Telemetrie für die technische Überwachung.
- **Agenteninventar (Copilot Agent Kit):** ein mandantenweiter Überblick über alle benutzerdefinierten Agenten für
  Administratoren.
- **Auswertung:** Testfälle (Frage plus optionale erwartete Antwort) in Testsätzen (bis zu 100 für die Auswertung einzelner Antworten); generiert, importiert oder
  geschrieben; Testmethoden: Antwortqualität, Inhaltssicherheit, Bedeutungs-, Text- und exakte Übereinstimmung,
  Schlüsselwortabgleich, Toolverwendung, benutzerdefiniert.
- **Ergebnisse:** Bestanden, Nicht bestanden, Ungültig, Fehler; Bestehensquote; Ausführungen vergleichen; exportieren;
  89 Tage aufbewahrt.
- **Testbereich, Auswertung und Überwachung:** manuelles Ausprobieren, wiederholbare automatisierte Tests, echte Nutzung.
- **Lebenszyklus:** vorstellen, bauen, auswerten, bereitstellen, überwachen und verbessern.

## Abgedeckte Prüfungsinhalte (Microsoft PL-900 Skills Measured)

**Domäne 5: Beschreiben Sie Funktionen und Fähigkeiten von Agenten in Microsoft Copilot Studio (20-25 %)**

- 5.2 Beschreiben, wie Agents in Copilot Studio verwaltet werden
