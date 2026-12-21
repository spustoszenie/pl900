# Flows erstellen: Konnektoren, Trigger, Aktionen und KI

*Wiederholung aus Modul 1: Ein Konnektor kapselt die API eines Dienstes und bietet Trigger und Aktionen; Standard und
Premium sind Lizenzkategorien.*

*Wiederholung aus Modul 6: Ein Cloud-Flow beginnt mit einem Trigger; automatisierte, sofortige und geplante Flows
unterscheiden sich durch den Trigger.*

## Aufbau eines Cloud-Flows

Jeder Cloud-Flow besteht aus denselben Teilen
(Learn: Cloud-Flows erstellen):

| Teil | Was es ist | Beispiel |
|---|---|---|
| Trigger | Das eine Ereignis, das den Flow startet | Wenn eine neue E-Mail eintrifft |
| Aktionen | Die Schritte, die nach dem Trigger der Reihe nach laufen | Die Anlage speichern, eine Nachricht posten |
| Verbindungen | Das angemeldete Konto, mit dem ein Konnektor einen Dienst erreicht | Ihr Office 365-Konto für Outlook |
| Dynamischer Inhalt | Werte aus früheren Schritten, die spätere Schritte verwenden können | Absender und Betreff der E-Mail |
| Ausdrücke | Formeln, die Werte berechnen oder umwandeln; geschrieben in der Ausdruckssprache von Cloud-Flows (der Workflow Definition Language), nicht in Power Fx (Ausdrücke) | `utcNow()` gibt das aktuelle Datum und die aktuelle Uhrzeit zurück |

Cloud-Flows erstellen Sie im Flow-Designer unter make.powerautomate.com, beginnend mit einem leeren Flow oder einer
**Vorlage** aus dem Vorlagenkatalog.

## Konnektor-Trigger

Jeder Cloud-Flow hat genau einen **Trigger**: das Ereignis, das ihn ausführt
(Trigger in Power Automate,
Learn: Trigger für Cloud-Flows).

| Triggerart | Startet den Flow, wenn | Beispiele |
|---|---|---|
| Automatisiert (Konnektor-Ereignis) | In einem verbundenen Dienst etwas passiert | Wenn eine neue E-Mail eintrifft (V3) (When a new email arrives (V3)) in Outlook; Beim Erstellen eines Elements in SharePoint; Wenn eine neue Antwort übermittelt wird in Forms; wenn eine Dataverse-Zeile hinzugefügt oder geändert wird |
| Sofortig (manuell) | Eine Person ihn startet | Einen Flow manuell auslösen (Manually trigger a flow); eine Schaltfläche in einer Canvas-App; für ein ausgewähltes SharePoint-Element oder eine Datei; für eine ausgewählte Teams-Nachricht |
| Geplant | Ein Zeitpunkt oder ein Intervall erreicht ist | Serie (Recurrence): täglich um 08:00, alle 15 Minuten, nur an Werktagen |
| HTTP-Anforderung | Ein anderes System die Webadresse des Flows aufruft | Wenn eine HTTP-Anforderung empfangen wird, für einen Dienst ohne Konnektor |

**Wie Konnektor-Trigger von Ereignissen erfahren:**

- **Abruftrigger** (polling trigger): Power Automate prüft den Dienst in einem Intervall („gibt es etwas Neues?“).
  Zwischen dem Ereignis und der Flowausführung kann eine kurze Verzögerung liegen.
- **Webhook-Trigger:** Der Dienst benachrichtigt Power Automate in dem Moment, in dem das Ereignis eintritt.

**Triggerbedingungen** (trigger conditions) filtern Ereignisse, bevor der Flow läuft, zum Beispiel nur E-Mails von einem
bestimmten Absender, mit Anlagen oder mit hoher Wichtigkeit. Das Filtern am Trigger vermeidet Tausende Ausführungen, die
nichts tun.

**Praxisbeispiel:** Ein Vertriebsteam erhält 500 E-Mails am Tag, möchte einen Flow aber nur für E-Mails mit „RFQ“ im
Betreff und einer Anlage. Der Outlook-Trigger nutzt einen Betrefffilter und „nur mit Anlagen“, daher läuft der Flow zehnmal
am Tag statt 500-mal.

## Konnektor-Aktionen

Eine **Aktion** ist ein Schritt, den der Flow ausführt. Aktionen laufen standardmäßig **der Reihe nach**, und die Ausgabe
jeder Aktion wird zum dynamischen Inhalt für die folgenden
(Learn: Aktionen für Cloud-Flows).

| Aktionsgruppe | Beispiele |
|---|---|
| Konnektor-Aktionen | Senden einer E-Mail (V2) in Outlook; Element erstellen in SharePoint; eine Nachricht in Teams posten; eine Zeile in Dataverse hinzufügen; Abrufen von Zeilen aus Excel |
| Genehmigungen | Starten und auf Genehmigung warten |
| Steuerelement (Control) | Bedingung (Ja oder Nein), Switch (mehrere Fälle), Auf jedes anwenden (Apply to each, Schleife über Elemente), Ausführen bis (Do until, wiederholen, bis wahr), parallele Verzweigungen, Bereich (Scope), Beenden (Terminate) |
| Datenvorgänge | Verfassen (Compose), Array filtern, Auswählen (Select), HTML-Tabelle erstellen, JSON analysieren |
| AI Builder | Dokumente verarbeiten, einen Prompt ausführen, Stimmung analysieren, Entitäten extrahieren |
| HTTP | Eine beliebige REST-API aufrufen |

### Logik in einem Flow

- **Bedingung** (Condition) teilt den Flow in einen Ja-Pfad und einen Nein-Pfad: „Wenn der Betrag über 1.000 liegt, eine
  Genehmigung anfordern; sonst automatisch genehmigen.“
- **Switch** wählt anhand eines Werts, etwa der Region, einen von mehreren Pfaden.
- **Auf jedes anwenden** führt dieselben Aktionen einmal pro Element aus, zum Beispiel einmal pro Anlage oder einmal pro
  Zeile.
- **Ausführen bis** wiederholt Aktionen, bis etwas wahr ist, zum Beispiel einen Status prüfen, bis er „Erledigt“ lautet.
- **Parallele Verzweigungen** führen unabhängige Aktionen gleichzeitig aus.

### Testen und Fehler beheben

Mit **Testen** (Test) führen Sie den Flow aus, im **Ausführungsverlauf** (run history) sehen Sie Ein- und Ausgabe jedes
Schritts, und die **Flowprüfung** (flow checker) findet vor dem Speichern fehlende Felder und ungültige Ausdrücke.

**Praxisbeispiel:** Ein Flow bearbeitet eine SharePoint-Liste überfälliger Rechnungen. „Auf jedes anwenden“ durchläuft
die Rechnungen; eine Bedingung prüft den Betrag; bei kleinen Beträgen geht eine Erinnerungs-E-Mail hinaus, große Beträge
gehen in einen Teams-Kanal für das Inkassoteam. Der Ausführungsverlauf zeigt genau, welche Rechnung fehlgeschlagen ist
und warum.

***Prüfungsfalle***
> Ein Flow hat **einen** Trigger und **viele** Aktionen. „Senden einer E-Mail“ ist eine Aktion, kein Trigger. „Wenn eine
> neue E-Mail eintrifft“ ist ein Trigger, keine Aktion.

## Mit KI Cloud-Flows erstellen und ändern

Mit Copilot in Power Automate bauen Sie einen Cloud-Flow, indem Sie ihn in normaler Sprache beschreiben
(Learn: Cloud-Flows mit Copilot erstellen).

**Einen Flow erstellen:**

1. Geben Sie auf der Startseite von Power Automate ein, was Sie automatisieren möchten, zum Beispiel: „Wenn im Formular
   Kundenfeedback eine neue Antwort übermittelt wird, speichere sie in einer SharePoint-Liste und poste eine
   Zusammenfassung im Kanal Support in Teams.“
2. Copilot schlägt einen Flow mit Trigger, Aktionen und Bedingungen vor. Sie verfeinern ihn im Gespräch.
3. Copilot richtet die **Verbindungen** ein, die der Flow braucht, und füllt Parameter aus, die er ableiten kann.
4. Sie erstellen den Flow; er öffnet sich im Designer, wo Sie ihn prüfen, fehlende Einstellungen ergänzen und ihn testen.

**Einen Flow ändern:** Im Designer nimmt der Copilot-Bereich Anfragen entgegen wie „ersetze die E-Mail-Aktion durch eine
Teams-Nachricht“, „füge eine Bedingung hinzu, die prüft, ob die Bewertung unter 3 liegt“, „führe das an jedem Werktag um
7 Uhr aus“ oder „pack diese Aktionen in ein Auf jedes anwenden“. Copilot erklärt auch, was ein vorhandener Flow tut.

**Gute Prompts schreiben:**

- Nutzen Sie das Muster „Wenn X passiert, tue Y“.
- Nennen Sie die Dienste: Outlook, SharePoint, Teams, Dataverse.
- Formulieren Sie Entscheidungen aus: „wenn der Betrag über 1.000 liegt, dann ..., sonst ...“.
- Sagen Sie, welche Daten zwischen den Schritten fließen: „mit Kundenname und Bewertung“.

Prüfen Sie den erzeugten Flow immer: Trigger, Verbindungen (wessen Konto verwendet wird), Bedingungen und wohin die Daten
gehen; testen Sie ihn, bevor Sie ihn einschalten.

**Praxisbeispiel:** Eine Office-Managerin tippt: „Jeden Freitag um 15 Uhr dem Team eine Teams-Nachricht mit der Liste der
SharePoint-Aufgaben schicken, die nächste Woche fällig sind.“ Copilot schlägt einen Serie-Trigger, eine SharePoint-Aktion
„Elemente abrufen“ mit Filter und eine Teams-Aktion zum Posten einer Nachricht vor. Die Managerin prüft den Filter, führt
einen Test aus und schaltet den Flow ein.

## Mit KI Desktop-Flows erstellen und ändern

Copilot ist auch in **Power Automate für Desktop** integriert
(Copilot in Power Automate für Desktop,
Learn: Desktop-Flows mit Copilot erstellen).

Was er kann:

| Fähigkeit | Was Sie tun | Beispiel |
|---|---|---|
| Einen Flow erstellen | Die Aufgabe in natürlicher Sprache beschreiben; Copilot erzeugt die Aktionen | „Lies die Excel-Datei mit neuen Kunden und schicke jedem eine Willkommens-E-Mail in Outlook“ |
| Schritte hinzufügen | Die Option „Einen Schritt hinzufügen“ (Add a step that) im Copilot-Bereich verwenden | „Füge einen Schritt hinzu, der eine Outlook-E-Mail sendet, wenn die Schleife beendet ist“ |
| Fragen beantworten | Fragen, wie etwas in Power Automate für Desktop geht | „Wie führe ich ein PowerShell-Skript aus?“ |
| Zusammenfassen | Copilot bitten, eine Aktion oder einen Unterflow zu erklären | „Fasse den Unterflow Main zusammen“ |

Was Sie wissen sollten:

- Erzeugte Aktionen sind im Designer markiert, sodass Sie sehen, was Copilot hinzugefügt hat.
- Schritte, die in einem Browser oder einer Anwendung klicken müssen, erhalten einen **Aktionsplatzhalter** (placeholder)
  für eine Aufzeichnung; Sie ergänzen ihn mit dem Rekorder oder entfernen ihn.
- Copilot erzeugt Aktionen aus einer Reihe unterstützter Kategorien, etwa Excel, E-Mail, Outlook, Word, Text, Variablen
  und Schleifen.
- Flows mit Copilot zu erstellen ist ein Vorschaufeature, das ein Geschäfts-, Schul- oder Unikonto und eine Umgebung in
  den USA erfordert; es ist für Englisch optimiert. Fragen beantworten und Zusammenfassen funktionieren in mehr Regionen
  (Stand: 2026-12-20).
- Testen Sie einen erzeugten Desktop-Flow im **beaufsichtigten** Modus, bevor Sie ihn unbeaufsichtigt nach Zeitplan
  laufen lassen.

**Praxisbeispiel:** Eine Buchhalterin lädt jeden Morgen denselben Kontoauszug herunter und kopiert Zahlen nach Excel. Sie
beschreibt die Aufgabe Copilot in Power Automate für Desktop. Copilot erzeugt die Excel- und Dateiaktionen und lässt einen
Platzhalter für die Anmeldeschritte auf der Bank-Website, die die Buchhalterin aufzeichnet. Nach einer Woche
beaufsichtigter Testläufe läuft der Flow jeden Morgen unbeaufsichtigt.

| | KI für Cloud-Flows | KI für Desktop-Flows |
|---|---|---|
| Wo | Startseite von Power Automate und der Flow-Designer | Power Automate für Desktop |
| Erzeugt | Trigger, Aktionen, Bedingungen und Verbindungen | Desktop-Aktionen; Aufzeichnungsplatzhalter für UI-Schritte |
| Ändern | Anfragen im Copilot-Bereich des Designers | „Einen Schritt hinzufügen“ im Copilot-Bereich |
| Außerdem | Erklärt einen vorhandenen Flow | Beantwortet Produktfragen, fasst Aktionen und Unterflows zusammen |

## Praktische Übungen

Optionale, empfohlene Übungen.

| Übung | Was Sie tun | Voraussetzungen laut Seite |
|---|---|---|
| Microsoft Learn: Trigger, Aktionen und Cloud-Flows erstellen | Die offiziellen Einheiten zu Triggern, Aktionen, Bedingungen, Schleifen und Tests lesen | Kostenlose Leseeinheiten |
| Microsoft Learn: Cloud-Flows mit Copilot erstellen und Desktop-Flows mit Copilot | Die offiziellen Einheiten mit Beispielprompts lesen | Kostenlose Leseeinheiten; Copilot für Desktop-Flows erfordert ein Geschäfts-, Schul- oder Unikonto |
| Power Automate | Aus einer Vorlage einen geplanten Flow bauen, der Ihnen selbst eine Nachricht in Teams postet, und dann den Ausführungsverlauf ansehen | Der Microsoft Teams-Konnektor ist ein Standardkonnektor, daher ist keine Premium-Lizenz nötig |

> Kostenhinweis: Premium-Konnektoren, unbeaufsichtigt laufende Desktop-Flows und AI Builder-Aktionen erfordern
> kostenpflichtige Lizenzen oder Credits. Üben Sie mit Standardkonnektoren und Testversionen.

## Wichtige Konzepte zur Wiederholung

- **Teile eines Cloud-Flows:** ein Trigger, Aktionen der Reihe nach, Verbindungen, dynamischer Inhalt, Ausdrücke.
- **Trigger:** automatisiert (Konnektor-Ereignis), sofortig (manuell, Schaltfläche in einer Canvas-App, ausgewähltes
  Element oder ausgewählte Nachricht), geplant (Serie), HTTP-Anforderung; Abruftrigger und Webhook-Trigger;
  Triggerbedingungen filtern Ausführungen.
- **Aktionen:** Konnektor-Aktionen, Genehmigungen, Steuerelement (Bedingung, Switch, Auf jedes anwenden, Ausführen bis,
  parallele Verzweigungen), Datenvorgänge, AI Builder, HTTP.
- **Testen:** Testen, Ausführungsverlauf, Flowprüfung.
- **KI für Cloud-Flows:** den Flow beschreiben, Copilot schlägt Trigger, Aktionen und Bedingungen vor und richtet
  Verbindungen ein; Flows im Copilot-Bereich des Designers ändern und erklären lassen; vor dem Einschalten prüfen und
  testen.
- **Gute Prompts:** „Wenn X passiert, tue Y“, Dienste nennen, Bedingungen und Daten ausformulieren.
- **KI für Desktop-Flows:** Flows aus einer Beschreibung erstellen, „Einen Schritt hinzufügen“, Fragen beantworten,
  Aktionen und Unterflows zusammenfassen; Aufzeichnungsplatzhalter für UI-Schritte; Vorschau, Geschäfts-, Schul- oder
  Unikonto.

## Abgedeckte Prüfungsinhalte (Microsoft PL-900 Skills Measured)

**Domäne 4: Veranschaulichen Sie die Funktionen von Power Automate (20-25 %)**

- 4.2 Beschreiben, wie grundlegende Flows mithilfe von Power Automate erstellt werden
