# Power Automate: Flowtypen und Anwendungsfälle

*Wiederholung aus Modul 1: Power Automate erstellt Flows, die Daten zwischen Apps und Diensten bewegen und Aktionen
auslösen; Cloud-Flows können automatisiert, sofortig oder geplant sein, und Desktop-Flows automatisieren Arbeit an einem
Computer.*

## Cloud-Flows und Desktop-Flows

Power Automate kennt zwei Familien von Flows. Der Unterschied liegt darin, **wo die Arbeit stattfindet**
(Learn: Cloud- und Desktop-Flows).

| | Cloud-Flows | Desktop-Flows |
|---|---|---|
| Läuft | In der Microsoft Cloud | Auf einem Windows-Computer, über dessen Benutzeroberfläche |
| Spricht mit Systemen über | Konnektoren und APIs | Mausklicks, Tastatureingaben und Lesen des Bildschirms, wie ein Mensch |
| Am besten für | Clouddienste mit Konnektoren: Outlook, SharePoint, Teams, Dataverse, Salesforce | Ältere und Desktopanwendungen ohne API, Websites ohne Konnektor, Dateien und Ordner |
| Erstellt in | Dem Flow-Designer unter make.powerautomate.com | Power Automate für Desktop |

### Arten von Cloud-Flows

Ein Cloud-Flow beginnt immer mit **einem Trigger**. Die Art des Triggers bestimmt, welche Art von Cloud-Flow es ist
(Übersicht über Cloud-Flows):

| Art | Startet, wenn | Beispiel |
|---|---|---|
| Automatisiert | In einem verbundenen Dienst ein Ereignis eintritt | Eine neue E-Mail trifft ein, ein SharePoint-Element wird erstellt, eine Dataverse-Zeile ändert sich |
| Sofortig (Instant) | Eine Person ihn startet | Ausführen im Power Automate-Portal, eine Schaltfläche in einer Canvas-App, eine ausgewählte Nachricht in Teams |
| Geplant | Ein festgelegter Zeitpunkt oder ein Intervall erreicht ist | Jeden Montag um 07:00, stündlich |

### Desktop-Flows

**Desktop-Flows** sind die robotergesteuerte Prozessautomatisierung (robotic process automation, RPA) von Power
Automate. Sie automatisieren Arbeit am Computer so, wie ein Mensch sie erledigen würde: die Anwendung öffnen, klicken,
tippen, Werte kopieren, Dateien speichern. Sie erstellen sie in **Power Automate für Desktop** mit Aktionen per Drag &
Drop oder indem Sie Ihre eigenen Schritte aufzeichnen
(Einführung in Desktop-Flows).

Desktop-Flows laufen in zwei Modi:

| Modus | Bedeutung | Beispiel |
|---|---|---|
| Beaufsichtigt (attended) | Läuft, während ein Benutzer angemeldet ist, oft neben dessen eigener Arbeit | Ein Sachbearbeiter startet einen Flow, der ein Formular in einem alten System ausfüllt, während er zusieht |
| Unbeaufsichtigt (unattended) | Läuft im Hintergrund auf einem Computer ohne angemeldeten Benutzer | Jede Nacht trägt ein Flow die Aufträge des Tages in das ERP-System ein |

**Anwendungsfälle für Desktop-Flows laut Microsoft:** Dateneingabe in eine ältere ERP-Anwendung, Daten von Behörden- oder
Lieferanten-Websites in eine Tabelle kopieren, heruntergeladene Dateien in Ordner sortieren sowie einen Bericht in einem
alten System erstellen und auf einer Netzwerkfreigabe speichern.

### Cloud- und Desktop-Flows zusammen

Die beiden Familien werden oft kombiniert. Ein Cloud-Flow übernimmt den Cloud-Teil und ruft für den Teil, der eine
Benutzeroberfläche braucht, einen Desktop-Flow auf.

**Praxisbeispiel (nach dem Beispiel von Microsoft):** Lieferantenrechnungen kommen per E-Mail. Ein automatisierter
**Cloud-Flow** bemerkt jede neue Rechnung in Outlook und startet einen **Desktop-Flow**, der die Rechnungsdaten in eine
alte Buchhaltungsanwendung ohne API eintippt. Wenn der Desktop-Flow fertig ist, schickt der Cloud-Flow dem Lieferanten
eine Bestätigung per E-Mail und aktualisiert eine SharePoint-Liste zur Nachverfolgung.

***Prüfungsfalle***
> Hat das Zielsystem einen Konnektor oder eine API, verwenden Sie einen Cloud-Flow. Wählen Sie einen Desktop-Flow nur, wenn die
> Arbeit über eine Benutzeroberfläche laufen muss, typischerweise eine ältere Desktopanwendung oder eine Website ohne Konnektor.

## Häufige Anwendungsfälle

Die Prüfungsinhalte nennen sechs Bereiche: Genehmigungen, Microsoft Teams, Outlook, SharePoint, Microsoft Forms und
Dokumentautomatisierung. Das PL-900-Training von Microsoft nennt zu jedem typische Szenarien
(Learn: Anwendungsfälle für Power Automate).

### Genehmigungen

Genehmigungen gehören zu den häufigsten Gründen für Power Automate: Spesenabrechnungen, Bestellanforderungen,
Vertragsprüfungen, Urlaubsanträge und die Veröffentlichung von Inhalten. Die zentrale Aktion ist **Starten und auf
Genehmigung warten** (Start and wait for an approval): Der Flow sendet die Anfrage, wartet, bis die genehmigenden Personen
antworten, und fährt dann mit dem Ergebnis fort
(Erste Schritte mit Genehmigungen).

| Genehmigungsart | Wie sie abgeschlossen wird | Passt, wenn |
|---|---|---|
| Genehmigen/Ablehnen, Jeder muss genehmigen | Alle genehmigenden Personen müssen zustimmen; eine Ablehnung beendet sie | Mehrere Personen müssen alle zustimmen, etwa Finanzen und Recht bei einem Vertrag |
| Genehmigen/Ablehnen, Zuerst antworten | Die erste Antwort entscheidet | Eine beliebige Führungskraft aus einer Gruppe darf genehmigen |
| Benutzerdefinierte Antworten, Auf alle Antworten warten | Sie legen die Antwortoptionen fest; alle antworten | Ein Team stimmt zwischen Optionen ab |
| Benutzerdefinierte Antworten, Auf eine Antwort warten | Sie legen die Optionen fest; die erste Antwort entscheidet | Eine Person wählt aus Optionen, etwa „Genehmigen“, „Ablehnen“, „Änderungen nötig“ |
| Sequenziell | Die genehmigenden Personen antworten nacheinander in einer festen Reihenfolge | Erst die Teamleitung, dann die Abteilungsleitung |

Genehmigende Personen antworten dort, wo sie ohnehin arbeiten: in einer **Outlook**-E-Mail mit Schaltflächen zum
Genehmigen und Ablehnen, in **Microsoft Teams** (in der App Genehmigungen oder als Karte in einem Chat) oder im
Genehmigungsbereich von Power Automate (approvals center).

Von Microsoft genannte Voraussetzungen (Stand: 2026-12-20): Genehmigungen nutzen eine Dataverse-Datenbank in der
Umgebung, die bei der ersten Verwendung automatisch angelegt wird (außerhalb der Standardumgebung muss ein Environment
Admin den ersten Genehmigungsflow ausführen), und eine Lizenz, die Standardkonnektoren umfasst.

**Praxisbeispiel:** Ein Mitarbeiter reicht in einer Canvas-App eine Bestellanforderung für einen Laptop ein. Ein Flow
startet eine sequenzielle Genehmigung: Die Teamleitung genehmigt in Teams, dann genehmigt die Person mit dem IT-Budget
aus Outlook. Nach der letzten Genehmigung legt der Flow eine Bestellung im Einkaufssystem an und informiert den
Mitarbeiter.

### Microsoft Teams

Flows können **auf Teams reagieren** (etwa auf eine ausgewählte Nachricht oder die Antwort auf eine adaptive Karte) und
**in Teams handeln** (eine Nachricht posten, eine Genehmigungskarte senden, einen Kanal oder eine Besprechung anlegen)
(Power Automate in Teams).

Beispielszenarien: in einem Projektkanal posten, wenn ein Meilenstein erreicht ist; einen Urlaubsantrag als
Genehmigungskarte an die Führungskraft senden; eine Kanalnachricht mit einem Schlüsselwort an das richtige Team
weiterleiten; beim Onboarding eines neuen Kunden einen Teams-Kanal anlegen und ein Kickoff-Meeting planen.

### Outlook

Flows können bei **eingehender E-Mail** starten, zum Beispiel mit dem Office 365 Outlook-Trigger **Wenn eine neue E-Mail
eintrifft (V3)** (When a new email arrives (V3)), gefiltert nach Absender, Betreff oder Anlagen, und sie können mit der
Aktion **Senden einer E-Mail (V2)** (Send an email (V2)) **E-Mails senden** oder Kalenderereignisse anlegen
(Office 365 Outlook-Konnektor).

Beispielszenarien: E-Mail-Anlagen in SharePoint speichern, bestimmte E-Mails an ein Teampostfach weiterleiten, neue
Kontakte in einem CRM erfassen, eine Genehmigung aus einer E-Mail starten.

### SharePoint

SharePoint-Listen und Dokumentbibliotheken dienen oft als einfache Geschäftsdatenbank, und Flows ergänzen den Prozess
drumherum
(SharePoint-Trigger und -Aktionen).

| Art | Beispiele |
|---|---|
| Trigger | Beim Erstellen eines Elements (When an item is created); Wenn ein Element oder eine Datei geändert wird; Beim Erstellen einer Datei; Wenn ein Element gelöscht wird |
| Aktionen | Element erstellen, Element aktualisieren, Elemente abrufen, Datei erstellen |

Beispielszenarien: eine neue Anfrage zum Lieferanten-Onboarding in einer Liste zur Genehmigung senden; wenn eine Datei in
eine Bibliothek hochgeladen wird, sie klassifizieren und in den richtigen Ordner verschieben; die Führungskraft in Teams
benachrichtigen, wenn der Status eines Projekts auf „Gefährdet“ wechselt; alte Elemente nach Zeitplan archivieren.

### Microsoft Forms

**Microsoft Forms** sammelt Antworten aus Umfragen, Anmeldungen und Anfragen. Der Trigger **Wenn eine neue Antwort
übermittelt wird** (When a new response is submitted), gefolgt von der Aktion **Abrufen von Antwortdetails** (Get
response details), liefert dem Flow die Antworten zur Weiterverarbeitung
(Microsoft Forms-Konnektor). Forms ist in Power Automate
ein Standardkonnektor und in Power Apps nicht verfügbar, daher ist ein Flow die übliche Brücke, die Forms-Antworten
nach SharePoint, Excel oder Dataverse bringt.

Beispielszenarien: jede Antwort in Excel oder Dataverse speichern und eine Bestätigungs-E-Mail senden; dringende
Supportanfragen anhand einer Antwort an einen erfahrenen Techniker weiterleiten; bei einer Schulungsanmeldung die Person
in eine SharePoint-Liste eintragen, eine Kalendereinladung senden und eine Willkommensnachricht in Teams posten.

### Dokumentautomatisierung

Viele Prozesse beginnen mit einem Dokument: einer Rechnung, einer Quittung, einem Vertrag, einem Antragsformular.
Die **Dokumentautomatisierung** (document automation) nutzt AI Builder, um **Dokumente zu lesen** und die Daten zu
extrahieren, sodass niemand sie abtippen muss.

So funktioniert es im Trainingsbeispiel von Microsoft:

1. **Ein Dokumentverarbeitungsmodell trainieren** in AI Builder, indem Sie mindestens fünf Beispieldokumente mit
   demselben Layout hochladen und die
   zu extrahierenden Felder markieren, etwa Rechnungsnummer, Lieferant, Summe und Datumsangaben. AI Builder bietet
   außerdem vorgefertigte Modelle für gängige Geschäftsszenarien.
2. **Die Aktion „Dokumente verarbeiten“** (Process documents, AI Builder) zu einem Cloud-Flow hinzufügen.
3. **Die extrahierten Werte** in den nächsten Aktionen **verwenden**: eine Dataverse-Zeile anlegen, eine SharePoint-Liste
   aktualisieren, eine Genehmigung starten.

Die Dokumentverarbeitung von AI Builder verbraucht AI Builder-Credits, getrennt von der Standardlizenz für Power
Automate.

**Praxisbeispiel:** Ein Unternehmen erhält mehr als 200 Lieferantenrechnungen im Monat als PDF-Anlagen. Ein Flow nimmt
jede Anlage, extrahiert die Rechnungsfelder mit AI Builder, legt einen offenen Datensatz an und sendet eine Genehmigung an
die Kostenstellenverantwortliche. Nach der Genehmigung legt der Flow den Verbindlichkeitseintrag an. Die Kreditorenbuchhaltung
bearbeitet nur noch die Ausnahmen.

## Bedarf und Flow zuordnen

| Geschäftsbedarf | Flow-Wahl |
|---|---|
| Jede Anlage aus den E-Mails eines Lieferanten in SharePoint speichern | Automatisierter Cloud-Flow, Outlook-Trigger, SharePoint-Aktion |
| Eine Führungskraft klickt auf eine Schaltfläche, um dem Team eine Erinnerung zu senden | Sofortiger Cloud-Flow |
| Jeden Morgen die Zahlen von gestern in einen Bericht kopieren | Geplanter Cloud-Flow |
| Daten in eine ältere Anwendung ohne API eingeben | Desktop-Flow, oft aus einem Cloud-Flow aufgerufen |
| Zwei Führungskräfte müssen beide einem Vertrag zustimmen | Genehmigung, Jeder muss genehmigen |
| Umfrageantworten gehen nach Excel und die Person erhält eine Bestätigung | Automatisierter Cloud-Flow, Forms-Trigger |
| Rechnungsdaten automatisch aus PDFs lesen | Cloud-Flow mit AI Builder-Dokumentverarbeitung |

## Praktische Übungen

Optionale, empfohlene Übungen.

| Übung | Was Sie tun | Voraussetzungen laut Seite |
|---|---|---|
| Microsoft Learn: Anwendungsfälle für Cloud- und Desktop-Flows und Anwendungsfälle für Power Automate | Die offiziellen Einheiten mit den Szenarien zu Genehmigungen, Teams, Outlook, SharePoint, Forms und Dokumentverarbeitung lesen | Kostenlose Leseeinheiten |
| Erste Schritte mit Genehmigungen | Aus einer Vorlage einen einfachen Genehmigungsflow bauen und ihn aus Outlook oder Teams genehmigen | Eine Lizenz mit Standardkonnektoren und eine Dataverse-Datenbank in der Umgebung |

> Kostenhinweis: Die Dokumentverarbeitung von AI Builder verbraucht AI Builder-Credits. Üben Sie sie nur in einer Testversion.

## Wichtige Konzepte zur Wiederholung

- **Cloud-Flow:** läuft in der Cloud mit Konnektoren; automatisiert (Ereignis), sofortig (Person), geplant (Zeit).
- **Desktop-Flow:** RPA in Power Automate für Desktop; arbeitet über die Benutzeroberfläche; für ältere Apps und Websites
  ohne Konnektoren; beaufsichtigt (Benutzer angemeldet) oder unbeaufsichtigt (Hintergrund, kein Benutzer).
- **Kombinieren:** Ein Cloud-Flow kann für den Teil, der eine Benutzeroberfläche braucht, einen Desktop-Flow starten.
- **Genehmigungen:** Starten und auf Genehmigung warten; Jeder muss genehmigen, Zuerst antworten, benutzerdefinierte
  Antworten (alle oder eine), sequenziell; beantwortet in Outlook, Teams oder im Genehmigungsbereich.
- **Teams:** Flows aus Nachrichten oder Karten auslösen; Nachrichten, Genehmigungskarten, Kanäle und Besprechungen
  anlegen.
- **Outlook:** Trigger „Wenn eine neue E-Mail eintrifft“; Aktionen zum Senden von E-Mails und für Kalender.
- **SharePoint:** Listen- und Datei-Trigger (erstellt, geändert, gelöscht) und Aktionen (Element erstellen,
  aktualisieren, Elemente abrufen).
- **Forms:** „Wenn eine neue Antwort übermittelt wird“ plus „Abrufen von Antwortdetails“.
- **Dokumentautomatisierung:** Die AI Builder-Dokumentverarbeitung extrahiert Felder aus Rechnungen und Formularen;
  verbraucht AI Builder-Credits.

## Abgedeckte Prüfungsinhalte (Microsoft PL-900 Skills Measured)

**Domäne 4: Veranschaulichen Sie die Funktionen von Power Automate (20-25 %)**

- 4.1 Beschreiben Sie Anwendungsfälle und Funktionen von Power Automate
