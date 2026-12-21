# Apps mit KI in Power Apps erstellen

*Wiederholung aus Modul 4: Canvas-Apps bieten volle Kontrolle über das Layout und viele Datenquellen; modellgesteuerte
Apps werden aus dem Dataverse-Datenmodell erzeugt.*

Früher begann eine App mit einem leeren Bildschirm oder einem leeren Tabellendesigner. Mit Copilot in Power Apps beginnt
sie mit einem Satz. Sie beschreiben die benötigte App, die KI schlägt Daten und Bildschirme vor, und Sie verfeinern das
Ergebnis im Gespräch. Sie prüfen das Ergebnis trotzdem selbst und sind dafür verantwortlich: Die KI liefert einen starken
ersten Entwurf, kein fertiges Produkt.

Alle drei hier behandelten Wege folgen demselben Muster:

1. **Beschreiben** Sie den Geschäftsbedarf in Alltagssprache.
2. **Prüfen** Sie, was die KI vorschlägt: Tabellen, Spalten, Beziehungen, Beispieldaten, Bildschirme.
3. **Verfeinern** Sie im Gespräch („füge eine Spalte Priorität hinzu“, „mach den Status zu einer Auswahl“).
4. **Speichern, testen und freigeben** Sie die App.

## Mit KI eine Canvas-App erstellen

Im Power Apps-Maker-Portal beginnen Sie auf der Startseite, indem Sie die gewünschte App beschreiben oder **Mit Daten
beginnen** (Start with data) wählen und neue Tabellen anlegen
(Learn: Canvas-App im Gespräch erstellen,
Apps im Gespräch erstellen).

Was Schritt für Schritt passiert:

1. **Sie beschreiben die App**, zum Beispiel: „Eine App für das Housekeeping im Hotel, die zeigt, welche Zimmer zu
   reinigen sind, sie als erledigt markiert und Schäden meldet.“
2. **Copilot legt zuerst die Daten an.** Er schlägt eine oder mehrere Dataverse-Tabellen mit Spalten, Datentypen,
   Beziehungen und erfundenen Beispielzeilen vor, angezeigt in einem Arbeitsbereich für neue Tabellen.
3. **Sie verfeinern die Daten im Gespräch**: Spalten hinzufügen oder entfernen, Datentypen ändern, eine verknüpfte
   Tabelle ergänzen. Sie können auch Daten aus Excel, einer CSV-Datei oder einer SharePoint-Liste importieren.
4. **Sie wählen „Speichern und Öffnen der App“** (Save and open app). Power Apps speichert die Tabellen und erzeugt eine
   Canvas-App mit Bildschirmen zum Durchsuchen der Zeilen und zum Erstellen oder Bearbeiten (das genaue Layout hängt von
   der App-Vorlage ab).
5. **Sie verbessern die App in Power Apps Studio weiter**, mit dem **Copilot-Bereich** (Copilot pane), zum Beispiel
   „füge einen Filter für Zimmer auf meiner Etage hinzu“ oder „ändere die Farbe der Kopfzeile“.
6. **Sie speichern, veröffentlichen und geben die App frei**, zum Beispiel für eine Microsoft Entra-Gruppe.

Von Microsoft genannte Voraussetzungen (Stand: 2026-12-20): eine Umgebung mit einer Dataverse-Datenbank und eine Rolle,
die Tabellen anlegen darf, etwa System Customizer.

**Praxisbeispiel:** Ein Facility-Koordinator an einer Universität braucht eine App für Reparaturanfragen an Geräten. Er
tippt einen Absatz, der die Anfragen, die Gebäude und die Statuswerte beschreibt. Copilot schlägt eine Tabelle
Reparaturanfrage und eine Tabelle Gebäude vor, verknüpft über eine Nachschlagespalte. Der Koordinator benennt eine Spalte
um, ergänzt eine Auswahl für die Priorität und öffnet die erzeugte App. Innerhalb einer Stunde testen die Techniker sie
auf ihren Smartphones.

## Mit KI eine modellgesteuerte App erstellen

Der Anfang ist derselbe: Sie beschreiben den Geschäftsbedarf, und Copilot schlägt Dataverse-Tabellen, Spalten,
Beziehungen und Beispieldaten vor, die Sie im Gespräch verfeinern. Der Unterschied liegt beim Speichern: Sie wählen, eine
**modellgesteuerte App** zu erstellen
(Learn: modellgesteuerte App im Gespräch erstellen).

Power Apps erzeugt dann die modellgesteuerten Bestandteile für Sie:

- **Formulare** zum Anzeigen und Bearbeiten jeder Zeile.
- **Ansichten** wie aktive Zeilen, inaktive Zeilen und meine Zeilen.
- **Navigation** zu jeder Tabelle der App.

Sie arbeiten im **App-Designer für modellgesteuerte Apps** weiter: eigene Ansichten und Dashboards hinzufügen und Seiten
ergänzen. Zu den Seitentypen gehört eine **generative Seite** (generative page), die ein KI-Agent aus Ihrer Beschreibung
erstellt, zum Beispiel einen eigenen Übersichtsbildschirm.

**Praxisbeispiel:** Eine IT-Abteilung möchte eine einfache App für das IT-Servicemanagement: Tickets, Geräte und
Benutzer, wobei Tickets mit Geräten verknüpft sind. Der IT-Leiter beschreibt das, Copilot schlägt die drei Tabellen und
ihre Beziehungen vor, und der Leiter speichert sie als modellgesteuerte App. Formulare, Ansichten und Navigation sind
sofort fertig. Anschließend ergänzt er ein Dashboard der offenen Tickets nach Priorität.

| Schritt | Canvas-App mit KI | Modellgesteuerte App mit KI |
|---|---|---|
| Bedarf beschreiben | Gleich | Gleich |
| Daten | Copilot schlägt Dataverse-Tabellen vor, Sie verfeinern | Gleich |
| Was erzeugt wird | Bildschirme zum Durchsuchen und Bearbeiten von Zeilen | Formulare, Ansichten und Navigation |
| Weiterer Ausbau | Power Apps Studio mit dem Copilot-Bereich | App-Designer für modellgesteuerte Apps, generative Seiten, Dashboards |

***Prüfungsfalle***
> In beiden Fällen baut Copilot **zuerst das Datenmodell** (Dataverse-Tabellen) und dann die App darauf. Die Wahl zwischen
> Canvas und modellgesteuert folgt weiterhin den Regeln aus Modul 4; die KI macht nur die erste Version schneller.

## KI-gestützte Apps mit der neuen Vibe-Erfahrung erstellen

Die **Vibe-Erfahrung** (vibe experience) in Power Apps ist eine KI-native Art zu bauen, manchmal „Vibe Coding“ genannt:
Sie beschreiben, was Sie wollen, und die KI erzeugt in einem Arbeitsbereich die **gesamte Lösung**: Datenmodell,
Geschäftslogik und Benutzeroberfläche
(Übersicht über Power Apps Vibe).

Der Unterschied zum Bauen von Canvas- und modellgesteuerten Apps mit Copilot:

| Aspekt | Copilot in Canvas- und modellgesteuerten Apps | Vibe-Erfahrung |
|---|---|---|
| Arbeitsbereich | Getrennte Schritte: erst Tabellen, dann der App-Designer | Ein gemeinsamer Arbeitsbereich für Plan, Daten und App |
| Was die KI erzeugt | Tabellen, dann eine Canvas- oder modellgesteuerte App | Eine komplette App mit Daten, Logik und Oberfläche zusammen |
| Wie Änderungen wirken | Sie ändern Tabellen und Bildschirme in ihren eigenen Designern | Eine Änderung an Plan, Daten oder App aktualisiert die anderen |
| Ergebnis | Canvas- oder modellgesteuerte App | Eine codebasierte App |

Wichtige Funktionen der Vibe-Erfahrung:

- **Planmodus** (in der Oberfläche: **Plan**): Bevor die KI etwas ändert, zeigt sie einen Plan dessen, was sie bauen
  oder ändern wird, und Sie prüfen und genehmigen ihn. So behalten Sie bei größeren Änderungen die Kontrolle.
- **Prompt verbessern** (prompt enhancement): Die KI erweitert Ihre kurze Beschreibung vor dem Bauen zu einem
  vollständigeren Prompt.
- **Diktat starten** (dictation): Sie können Ihre Beschreibung sprechen, statt sie zu tippen.

Microsoft kennzeichnet die Vibe-Erfahrung als Vorschaufeature, verfügbar in ausgewählten Regionen und auf Englisch
(Stand: 2026-12-20). Ein Administrator muss Copilot in Power Apps für den Mandanten zulassen.

**Praxisbeispiel:** Ein kleines Vertriebsteam möchte eine App, um Kundenbesuche zu erfassen, festzuhalten, was besprochen
wurde, und die in dieser Woche fälligen Nachfassaktionen zu sehen. Die Teamleiterin beschreibt das in zwei Sätzen. Im
Planmodus zeigt die Vibe-Erfahrung die geplanten Tabellen (Kunden, Besuche, Nachfassaktionen), die Logik (eine
Nachfassaktion ist sieben Tage nach einem Besuch fällig) und die Bildschirme. Die Teamleiterin genehmigt den Plan, die KI
baut die App, und die Teamleiterin bittet um eine Änderung: „Zeige überfällige Nachfassaktionen in Rot.“ Plan, Daten und
App werden gemeinsam aktualisiert.

## Verantwortungsvoll mit KI-erzeugten Apps arbeiten

Die KI macht die erste Version schnell, aber der Ersteller bleibt für das Ergebnis verantwortlich:

- **Datenmodell prüfen.** Datentypen und Beziehungen lassen sich nur schwer ändern, sobald echte Daten vorhanden sind.
  Prüfen Sie sie vor dem Speichern.
- **Beispieldaten ersetzen.** Die Zeilen, die Copilot anlegt, sind erfunden und nur für Tests gedacht.
- **Sicherheit prüfen.** Legen Sie fest, wer die App erhält und welche Sicherheitsrollen nötig sind. Eine App
  freizugeben gewährt keinen Datenzugriff.
- **Mit echten Benutzern testen.** Erzeugte Bildschirme sind ein Ausgangspunkt; die Benutzer sagen Ihnen, was fehlt.

*Wiederholung aus Modul 1: Copilot nutzt nur Daten, auf die der angemeldete Benutzer zugreifen kann, und Prompts werden
ohne Zustimmung des Administrators nicht zum Training der zugrunde liegenden Modelle verwendet.*

## Praktische Übungen

Optionale, empfohlene Übungen.

| Übung | Was Sie tun | Voraussetzungen laut Seite |
|---|---|---|
| Microsoft Learn: Canvas-App im Gespräch erstellen | Die offizielle Anleitung lesen, dann im Maker-Portal eine eigene kleine App beschreiben und die erzeugte App öffnen | Dataverse-Datenbank in der Umgebung und eine Rolle, die Tabellen anlegen darf, etwa System Customizer |
| Microsoft Learn: modellgesteuerte App im Gespräch erstellen | Die Anleitung lesen; dieselben Tabellen als modellgesteuerte App speichern und mit der Canvas-App vergleichen | Wie oben |

> Kostenhinweis: Nutzen Sie für Übungen eine Testumgebung, niemals eine Produktionsumgebung Ihres Unternehmens.

## Wichtige Konzepte zur Wiederholung

- **Muster für das Bauen mit KI:** Bedarf beschreiben, Vorschläge der KI prüfen, im Gespräch verfeinern, speichern,
  testen, freigeben.
- **Canvas-App mit KI:** Copilot schlägt Dataverse-Tabellen mit Beispieldaten vor, Sie verfeinern sie, dann erzeugt Power
  Apps Bildschirme zum Durchsuchen und Bearbeiten von Zeilen; weiter in Power Apps Studio mit dem Copilot-Bereich.
- **Modellgesteuerte App mit KI:** derselbe Datenschritt, dann erzeugt Power Apps Formulare, Ansichten und Navigation;
  weiter im App-Designer mit Dashboards und generativen Seiten.
- **Daten zuerst:** In beiden Fällen baut Copilot zuerst das Dataverse-Datenmodell, dann die App.
- **Vibe-Erfahrung:** KI-natives „Vibe Coding“ in einem Arbeitsbereich; erzeugt Daten, Logik und Oberfläche zusammen;
  Planmodus zur Prüfung vor Änderungen; Prompt verbessern und Diktat; codebasiertes Ergebnis; Vorschau.
- **Verantwortung des Erstellers:** Datentypen und Beziehungen prüfen, Beispieldaten ersetzen, Sicherheit festlegen, mit
  Benutzern testen.

## Abgedeckte Prüfungsinhalte (Microsoft PL-900 Skills Measured)

**Domäne 3: Veranschaulichen der Funktionen von Power Apps (20-25 %)**

- 3.2 Beschreiben, wie Grundlegende Apps mithilfe von Power Apps erstellt werden
