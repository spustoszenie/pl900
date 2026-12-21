# Power Platform und ihr Geschäftswert

## Was Power Platform ist

Die meisten Unternehmen arbeiten mit einer Mischung aus großen Systemen (ERP, CRM, E-Mail) und Hunderten kleiner,
manueller Prozesse drumherum: eine Tabelle, in der Geräteausleihen erfasst werden, eine E-Mail-Kette zur Genehmigung von
Reisen, ein Papierformular, das ein Techniker vor Ort ausfüllt. Diese Prozesse sind zu klein für ein vollständiges
Softwareprojekt, kosten aber zusammen viel Zeit.

Microsoft Power Platform ist eine Sammlung von **Low-Code**-Werkzeugen für genau diese Lücke. Low-Code bedeutet, dass Sie
überwiegend durch Konfigurieren und Ziehen von Komponenten bauen, mit einer Formelsprache für die Logik, statt eine
vollständige Anwendung in einer Programmiersprache zu schreiben. Wer damit baut, heißt **Ersteller** (Maker). Ein Ersteller
kann ein Fachanwender sein, der den Prozess gut kennt (oft Citizen Developer genannt), oder ein professioneller
Entwickler, der schneller liefern möchte.

Der Power Platform-Dokumentationshub gliedert die Plattform in
Produkte und gemeinsame Funktionen:

| Produkt | Was Sie damit bauen | Typische Nutzer des Ergebnisses |
|---|---|---|
| Power Apps | Geschäfts-Apps für Smartphone, Tablet und Browser | Mitarbeitende |
| Power Automate | Automatisierte Workflows zwischen Apps und Diensten sowie Automatisierung von Desktopaufgaben | Läuft im Hintergrund für Mitarbeitende |
| Power Pages | Geschäftswebsites für Personen außerhalb der Organisation | Kunden, Partner, Bürgerinnen und Bürger |
| Copilot Studio | KI-Agenten, die Gespräche führen und Aktionen ausführen | Mitarbeitende oder Kunden |
| Power BI | Berichte und Dashboards zur Datenanalyse | Analysten und Führungskräfte |

| Gemeinsame Funktion | Was sie jedem Produkt hinzufügt |
|---|---|
| Microsoft Dataverse | Einen verwalteten Cloud-Datenspeicher für Geschäftsdaten |
| Konnektoren | Fertige Verbindungen zu Hunderten von Diensten und Datenquellen |
| Copilot und generative KI | Lösungen in natürlicher Sprache erstellen und nutzen |
| AI Builder | Vorgefertigte und benutzerdefinierte KI-Modelle (zum Beispiel zum Lesen von Dokumenten) |
| Power Fx | Die Low-Code-Formelsprache der gesamten Plattform |

Power BI gehört zur Plattform, ist aber nicht Teil der Prüfungsinhalte. Sie müssen es nur als Analyseprodukt erkennen.

Die Produkte sind für die Zusammenarbeit gedacht. Eine echte Lösung kombiniert meist mehrere davon: Eine App erfasst
Daten, ein Flow verarbeitet sie, Dataverse speichert sie, und ein Agent beantwortet Fragen dazu.

## Power Apps: Anwendungen erstellen

Mit **Power Apps** erstellen Sie schnell maßgeschneiderte Geschäfts-Apps. Laut der
Power Apps-Übersicht kann eine App mit Daten in
Dataverse oder in anderen Quellen wie SharePoint, Microsoft 365, Dynamics 365 und SQL Server arbeiten. Die Apps sind
reaktionsfähig: Dieselbe App läuft im Browser und auf Smartphone oder Tablet.

Power Apps bietet zwei Low-Code-App-Typen, die ein späteres Modul ausführlich behandelt, dazu Code-Apps (Web-Apps, die
professionelle Entwickler in Code schreiben und auf Power Platform ausführen) und Pläne (KI-generierte Lösungsentwürfe):

- **Canvas-Apps** (canvas apps): Sie gestalten den Bildschirm frei, wie eine Folie, und verbinden ihn mit Daten. Gut
  geeignet, wenn Layout und Benutzererlebnis zählen, zum Beispiel für eine mobile App für Außendienstmitarbeitende.
- **Modellgesteuerte Apps** (model-driven apps): Sie beginnen mit dem Datenmodell in Dataverse, und Formulare, Ansichten
  und Navigation der App werden daraus erzeugt. Gut geeignet für prozesslastige Arbeit im Backoffice, zum Beispiel
  Fallmanagement.

**Geschäftswert:**

- **Manuelle Prozesse digitalisieren.** Aus Papierformularen, E-Mails und Tabellen wird eine App mit Prüfungen und
  einem einzigen Datenspeicher.
- **Tempo.** Eine einfache App kann in wenigen Tagen von jemandem gebaut werden, der den Prozess kennt, ohne auf den
  Rückstau eines Entwicklungsteams zu warten.
- **Eine App auf jedem Gerät.** Dieselbe App funktioniert im Büro und im Außeneinsatz.
- **Raum zum Wachsen.** Professionelle Entwickler können Apps mit Code, Plug-Ins und benutzerdefinierten Konnektoren
  erweitern, wenn die Low-Code-Möglichkeiten nicht reichen.

**Praxisbeispiel:** Ein regionaler Facility-Management-Dienstleister erfasst Gebäudeinspektionen auf Papier. Die
Prüfer füllen vor Ort ein Formular aus, scannen es im Büro, und eine Koordinatorin tippt die Ergebnisse in Excel ab. Mit
einer Canvas-App füllt der Prüfer die Checkliste auf dem Tablet aus, macht Fotos mit der Tablet-Kamera und sendet sie
ab. Die Daten landen sofort an einem Ort, und die Koordinatorin tippt nichts mehr ab.

Das Erstellen von Apps in der Standardumgebung ist kostenlos; für das Ausführen der erstellten Apps ist eine Lizenz
erforderlich, und eine 30-tägige Testversion ist verfügbar (Power Apps-Übersicht, Stand: 2026-12-20).

## Power Automate: Prozesse automatisieren

**Power Automate** automatisiert wiederkehrende Aufgaben und Geschäftsprozesse. Es erstellt Workflows, sogenannte
**Flows**, die Daten zwischen Apps und Diensten bewegen und Aktionen auslösen. Typische Aufgaben sind das Synchronisieren
von Dateien, das Senden von Benachrichtigungen und das Sammeln von Daten.

| Flowtyp | Was ihn startet | Praxisbeispiel |
|---|---|---|
| Automatisierter Cloud-Flow | Ein Ereignis, zum Beispiel eine neue E-Mail oder eine neue Datei | Wenn ein Lieferant eine Rechnung per E-Mail schickt, die Anlage in SharePoint speichern und die Kreditorenbuchhaltung benachrichtigen |
| Sofortiger Cloud-Flow | Eine Person drückt eine Schaltfläche | Ein Schichtleiter tippt in einer Canvas-App auf seinem Smartphone auf eine Schaltfläche, um dem Team „Schicht begonnen“ zu melden |
| Geplanter Cloud-Flow | Ein Zeitplan | Jeden Morgen um 06:00 die Verkaufszahlen des Vortags in eine Berichtsliste kopieren |
| Desktop-Flow | Läuft auf einem Windows-Computer und arbeitet über die Benutzeroberfläche | Daten aus einer alten Desktopanwendung ohne API in ein Websystem übertragen, so wie eine Person klicken und tippen würde |
| Geschäftsprozessflow | Wird in modellgesteuerten Apps verwendet | Einen Vertriebsmitarbeiter durch feste Phasen (qualifizieren, anbieten, abschließen) führen, damit kein Schritt fehlt |

Die drei Cloud-Flow-Typen stammen aus der
Übersicht über Cloud-Flows. **Desktop-Flows** sind die
robotergesteuerte Prozessautomatisierung (robotic process automation, RPA) von Power Automate: Sie automatisieren Arbeit
an einem Computer, indem Mausklicks und Tastatureingaben aufgezeichnet oder konfiguriert werden. Das hilft bei
Altanwendungen ohne API
(Einführung in Desktop-Flows).

**Geschäftswert:**

- **Weniger manuelle Schritte und weniger Fehler.** Ein Flow führt dieselben Schritte jedes Mal gleich aus.
- **Schnellere Prozesse.** Genehmigungen und Benachrichtigungen dauern Minuten, statt in einem Posteingang zu warten.
- **Automatisierung alter Systeme.** Desktop-Flows erreichen Anwendungen, mit denen Clouddienste nicht direkt sprechen
  können.
- **Menschen urteilen statt kopieren.** Mitarbeitende verbringen ihre Zeit mit Entscheidungen statt mit dem Übertragen
  von Daten.

**Praxisbeispiel:** Ein Personalteam nimmt jeden Monat 20 neue Mitarbeitende auf. Jedes Mal schreibt jemand der IT
wegen eines Laptops, bittet das Facility-Team um einen Ausweis und fügt die Person drei Teams-Kanälen hinzu. Ein
automatisierter Cloud-Flow startet, sobald HR eine neue Person in eine Liste einträgt, und versendet alle Anfragen auf
einmal, mit bereits eingetragenem Startdatum.

## Microsoft Dataverse: Geschäftsdaten organisieren

**Microsoft Dataverse** ist ein Cloud-Datenspeicher für Geschäfts-Apps. Die Daten liegen in **Tabellen** (tables) aus
Zeilen und Spalten, ähnlich wie in einer Datenbank, aber Dataverse verwaltet zusätzlich Sicherheit, Geschäftslogik und
Metadaten für Sie
(Was ist Dataverse?).

Was Dataverse im Vergleich zu einer Tabellenkalkulation oder einer einfachen Liste bietet:

| Bedarf | Was Dataverse bereitstellt |
|---|---|
| Gängige Geschäftsdaten | Einen Grundbestand an **Standardtabellen** (zum Beispiel Account und Contact) plus eigene, benutzerdefinierte Tabellen |
| Sicherheit | Rollenbasierte Sicherheit mit Steuerung nach Unternehmenseinheit, nach Zeile und nach Spalte |
| Datenqualität | Geschäftsregeln, berechnete Spalten und Prüfungen an einer Stelle, gültig für jede App und jeden Flow |
| Integration | Daten aus mehreren Quellen in einem Speicher; Import mit Power Query oder aus Excel- und CSV-Dateien |
| Wiederverwendung | Dieselben Daten nutzen Power Apps, Power Automate, Power BI und Dynamics 365-Apps |

**Geschäftswert:** ein vertrauenswürdiger Datenspeicher statt Kopien derselben Kundenliste in zehn Tabellen, mit
Sicherheit und Regeln, die einmal festgelegt werden.

**Praxisbeispiel:** Ein Schulungsanbieter speichert Kursbuchungen in drei Excel-Dateien, die drei verschiedenen
Vertriebsmitarbeitenden gehören. Die Preise unterscheiden sich, und niemand weiß, welche Datei aktuell ist. Werden die
Buchungen in eine Dataverse-Tabelle übernommen, gibt es eine einzige Wahrheit, eine Regel, dass jede Buchung ein
Kursdatum braucht, und Sicherheitsrollen, damit jede Vertriebskraft nur ihre eigenen Kunden sieht.

Das nächste Modul behandelt Dataverse ausführlich.

## Konnektoren: Dienste und Daten integrieren

Ein **Konnektor** (connector) ist eine fertige Verbindung zu einem Dienst oder einer Datenquelle, zum Beispiel Office 365
Outlook, SharePoint, Salesforce oder Dropbox. Im Hintergrund kapselt er die API des Dienstes, sodass ein Ersteller den
Dienst ohne eigene API-Aufrufe nutzen kann. Power Apps, Power Automate, Copilot Studio und Azure Logic Apps verwenden
dieselben Konnektoren
(Konnektorenübersicht).

Ein Konnektor bietet zwei Arten von Vorgängen:

- **Trigger** starten einen Flow, wenn etwas passiert, zum Beispiel „wenn ein neues Element hinzugefügt wird“.
- **Aktionen** (actions) führen etwas aus, zum Beispiel „eine Datei erstellen“ oder „eine E-Mail senden“.

| Konnektorkategorie | Bedeutung | Beispiel |
|---|---|---|
| Standard | Mit den Power Apps- und Power Automate-Rechten vieler Microsoft 365-Lizenzen nutzbar | SharePoint, Office 365 Outlook, Microsoft Teams |
| Premium | Erfordert eine Premium-Lizenz wie Power Apps Premium oder Power Automate Premium; in der Konnektorliste mit einem Premium-Symbol gekennzeichnet | Salesforce, SQL Server |
| Benutzerdefiniert | Von Ihnen für eine API ohne vorgefertigten Konnektor erstellt | Die eigene Bestell-API des Unternehmens |

Die Konnektorreferenz kennzeichnet
Premium-Konnektoren mit einem Symbol, und die
Lizenzierungsübersicht erklärt die
Aufteilung: Die App- und Flow-Rechte vieler Microsoft 365-Pläne decken Microsoft 365-Daten und Standard-Konnektoren ab,
alles im Premium-Bereich erfordert eine eigenständige Lizenz. Die Seite jedes Konnektors zeigt seine Kategorie,
zum Beispiel ist Salesforce Premium und
SharePoint Standard (Stand: 2026-12-20).

Ein **benutzerdefinierter Konnektor** (custom connector) kapselt eine REST-API, für die es keinen vorgefertigten
Konnektor gibt. Sie beschreiben die API mit einer OpenAPI-Definition, einer Postman-Sammlung oder von Grund auf im
Assistenten für benutzerdefinierte Konnektoren (eine OpenAPI-Definition ist eine Standarddatei, die die Vorgänge einer
API beschreibt; eine Postman-Sammlung ist ein gespeicherter Satz von API-Anfragen aus dem Werkzeug Postman) und wählen die Authentifizierung (OAuth 2.0, Standard oder
API-Schlüssel; empfohlen wird Microsoft Entra ID)
(benutzerdefinierte Konnektoren).

Daten im Unternehmensnetzwerk, zum Beispiel auf einem lokalen SQL Server, erreichen Sie über das **lokale
Datengateway** (on-premises data gateway): einen Windows-Dienst im Netzwerk, der Anfragen in die Cloud weiterleitet und
dabei nur ausgehende Verbindungen nutzt, sodass keine eingehenden Firewall-Ports nötig sind. Power Apps, Power Automate
und Power BI verwenden es
(lokales Datengateway).

**Geschäftswert:** Integration ohne Code. Ein Ersteller verbindet per Konfiguration eine App mit SharePoint, einen Flow
mit Outlook und einen Agenten mit einem CRM, und die IT behält einen einheitlichen Weg, jeden Dienst anzubinden.

**Praxisbeispiel:** Ein Hersteller führt seine Lagerbestände in einer lokalen SQL Server-Datenbank. Der Vertrieb trägt
Kundenaufträge in eine SharePoint-Liste ein. Ein Flow nutzt den SharePoint-Trigger „Beim Erstellen eines Elements“ (When
an item is created) und danach die SQL Server-Aktion, die den Lagerbestand liest, wobei die Datenbank über das lokale
Datengateway erreicht wird. Da SQL Server ein Premium-Konnektor ist, braucht der Flow eine Premium-Lizenzierung, die bei
SharePoint allein nicht nötig wäre.

***Prüfungsfalle***
> Premium bedeutet nicht „besser“ oder „von Microsoft“. Es ist eine Lizenzkategorie. Ein Microsoft 365-Benutzer kann mit
> Standard-Konnektoren wie SharePoint und Outlook bauen, aber die Benutzer einer App mit einem Premium-Konnektor brauchen
> eine Premium-Lizenz. Auch ein Flow mit einem Premium-Konnektor braucht eine Premium-Lizenzierung: pro Benutzer oder
> pro Flow mit einer Power Automate Process-Lizenz, die alle Benutzer dieses Flows abdeckt
> (Power Automate-Lizenzierung).

## Power Pages: Websites erstellen

**Power Pages** ist eine Low-Code-Plattform zum Erstellen, Hosten und Verwalten sicherer, **nach außen gerichteter**
Geschäftswebsites
(Einführung in Power Pages). Während Power Apps den
Mitarbeitenden dient, richtet sich Power Pages an Personen außerhalb der Organisation: Kunden, Partner, Lieferanten oder
Bürgerinnen und Bürger.

Was eine Power Pages-Website kann
(Power Pages-Funktionen):

- **Dataverse**-Daten über Formulare, Ansichten, Diagramme und Dashboards anzeigen und erfassen.
- Besucher sich mit externen Identitätsanbietern **anmelden** lassen oder anonymen Zugriff erlauben, mit
  Autorisierungsregeln, die steuern, wer welche Daten sieht.
- Mit **Vorlagen** beginnen und die Website im **Designstudio** gestalten, das Arbeitsbereiche für Seiten, Stil, Daten,
  Einrichtung und Sicherheit hat.
- Einen **Copilot Studio-Agenten** auf der Website einbinden, damit Besucher Fragen stellen können.
- Auf von Microsoft gehosteter Infrastruktur mit TLS-Verschlüsselung und DDoS-Schutz laufen, ohne eigene Webserver.

**Geschäftswert:** ein professionelles, sicheres Portal auf denselben Daten wie die internen Apps, viel schneller
erstellt als ein individuelles Webprojekt.

**Praxisbeispiel:** Eine Stadtverwaltung lässt Bürgerinnen und Bürger defekte Straßenlaternen melden. Auf einer Power
Pages-Website meldet sich eine Bürgerin an, übermittelt den Standort und ein Foto und prüft später den Status. Dieselbe
Meldung erscheint in der internen modellgesteuerten App der Stadt, wo ein Techniker zugewiesen wird. Beide Seiten
arbeiten mit einer Dataverse-Tabelle.

| Bedarf | Power Apps | Power Pages |
|---|---|---|
| Hauptzielgruppe | Mitarbeitende in der Organisation | Externe Besucher |
| Anmeldung | Organisationskonten | Externe Identitätsanbieter oder anonym |
| Ergebnis | Eine App auf Smartphone, Tablet oder im Browser | Eine öffentliche Website oder eine Website für Partner |

## Copilot und generative KI in Power Platform

**Copilot** ist Microsofts Name für seine Assistenten mit generativer KI. In Power Platform beschreiben Ersteller mit
Copilot in natürlicher Sprache, was sie möchten, und Copilot erstellt oder ändert die Lösung für sie. **Generative KI**
(generative AI) ist KI, die aus einem Prompt neue Inhalte erzeugt (Text, Formeln, App-Bildschirme, Flows).

Microsoft listet die Copilot-Features je Produkt auf der Seite
Copilot in Power Platform auf (Details zu Power Pages:
Copilot und KI-Features in Power Pages):

| Produkt | Was generative KI für Ersteller oder Benutzer tut |
|---|---|
| Power Apps | Eine App im Gespräch erstellen und mit Anweisungen in natürlicher Sprache ändern |
| Power Automate | Flows erstellen und ändern, indem der Prozess beschrieben wird |
| Power Pages | Webseiten, Farbdesigns, Formulare und Texte für die Website erzeugen und einen Agenten für Besucher hinzufügen |
| Copilot Studio | Agenten durch Beschreiben erstellen; Agenten erzeugen Antworten aus Wissensquellen |
| AI Builder | Fertige KI-Modelle, zum Beispiel zum Auslesen von Feldern aus Rechnungen, in Apps und Flows |

**AI Builder** bietet vorgefertigte Modelle für gängige Geschäftsszenarien und lässt Sie benutzerdefinierte Modelle für
Ihre eigenen Daten erstellen; er wird aus Power Apps und Power Automate heraus genutzt, zum Beispiel zur
Dokumentverarbeitung in einem Flow
(AI Builder-Übersicht).

**Wie Copilot mit Daten umgeht** (aus den
häufig gestellten Fragen zu Datensicherheit und Datenschutz bei Copilot,
Stand: 2026-12-20):

- Copilot läuft auf Azure OpenAI in der Microsoft Cloud.
- Prompts und Antworten werden nicht zum Training der Modelle von OpenAI verwendet und nicht zum Training der Modelle
  von Microsoft, es sei denn, der Mandantenadministrator stimmt der Datenfreigabe zu.
- Copilot nutzt nur Daten, auf die der angemeldete Benutzer zugreifen darf.
- KI-Ergebnisse können falsch sein, daher prüfen Ersteller oder Benutzer sie, bevor sie sich darauf verlassen.

**Geschäftswert:**

- **Niedrigere Einstiegshürde.** Ein Fachanwender, der noch nie eine App gebaut hat, beschreibt den Bedarf und erhält
  einen funktionierenden Ausgangspunkt.
- **Schnellere Lieferung.** Erfahrene Ersteller sparen sich wiederkehrende Einrichtungsarbeit.
- **Intelligentere Prozesse.** KI liest Dokumente, fasst Inhalte zusammen und beantwortet Fragen in Apps, Flows und
  Agenten.

**Praxisbeispiel:** Ein Logistikkoordinator schreibt: „Ich brauche eine App, um Lieferreklamationen mit Kunde, Datum,
Art und Status zu erfassen, und einen Bildschirm, um jede Reklamation einem Fahrer zuzuweisen.“ Copilot schlägt die
Tabelle und die App-Bildschirme vor. Der Koordinator prüft das Ergebnis, benennt zwei Spalten um und hat in einer Stunde
einen funktionierenden Prototyp.

## Copilot Studio: Agenten erstellen

In **Microsoft Copilot Studio** erstellen, testen und betreiben Ersteller KI-**Agenten**, überwiegend durch
Konfigurieren statt Programmieren
(Was ist Copilot Studio?).
Ein Agent ist ein KI-Assistent, der ein Gespräch in natürlicher Sprache führt, aus **Wissensquellen** (knowledge
sources) antwortet (zum Beispiel einer SharePoint-Website oder einer Website) und mit Tools **Aktionen** ausführt (zum
Beispiel ein Ticket über einen Konnektor anlegt).

Ein fertiger Agent wird **in Kanälen veröffentlicht**, also an den Orten, an denen Menschen mit ihm sprechen: Microsoft
Teams, Microsoft Copilot, eine Website oder eine mobile App.

**Geschäftswert:**

- **Antworten rund um die Uhr.** Häufige Fragen werden sofort beantwortet, ohne auf eine Person zu warten.
- **Entlastung der Supportteams.** Mitarbeitende kümmern sich um komplexe Fälle, der Agent um die Routine.
- **Handeln, nicht nur antworten.** Über Konnektoren und Tools kann ein Agent einen Bestellstatus prüfen oder einen
  Termin buchen, statt nur zu erklären, wie das geht.
- **Low-Code.** Fachexperten können Agenten selbst erstellen und pflegen.

**Praxisbeispiel:** Ein interner IT-Helpdesk erhält im Monat 300 Tickets mit der Frage, wie man ein Kennwort
zurücksetzt oder sich mit dem VPN verbindet. Ein Agent in Teams beantwortet diese Fragen aus der IT-Wissensdatenbank und
legt, wenn er nicht helfen kann, ein Ticket mit dem Gesprächsverlauf an. Der Helpdesk sieht jetzt überwiegend echte
Probleme.

## Alles zusammen

| Geschäftsbedarf | Antwort von Power Platform |
|---|---|
| Mitarbeitende brauchen ein mobiles Formular statt Papier | Power Apps (Canvas-App) |
| Ein Prozess wartet in E-Mail-Posteingängen auf Genehmigung | Power Automate (Cloud-Flow mit Genehmigung) |
| Daten werden zwischen einem alten Desktopsystem und einem Websystem kopiert | Power Automate (Desktop-Flow) |
| Kundendaten sind über viele Tabellen verstreut | Dataverse |
| Eine App muss Daten aus Salesforce und SharePoint nutzen | Konnektoren |
| Kunden brauchen ein Portal, um Anfragen einzureichen und zu verfolgen | Power Pages |
| Mitarbeitende brauchen jederzeit Antworten auf Routinefragen | Copilot Studio-Agent |
| Ein Ersteller möchte schneller bauen, indem er die Lösung beschreibt | Copilot und Features für generative KI |

## Praktische Übungen

Optionale, empfohlene Übungen. Die Microsoft Learn-Module sind Leseeinheiten mit Wissensüberprüfungen.

| Übung | Was Sie tun | Voraussetzungen laut Seite |
|---|---|---|
| Microsoft Learn: Beschreiben des Geschäftswerts von Microsoft Power Platform | Das offizielle Modul zum Nutzen jedes Produkts lesen und die Modulbewertung bearbeiten | Kostenlos; Teil des Lernpfads „Explore the fundamentals of Microsoft Power Platform“ |
| Power Apps-Startseite | Das Maker-Portal öffnen, die App-Vorlagen und das Copilot-Eingabefeld ansehen | Erstellen in der Standardumgebung ist kostenlos; das Ausführen von Apps erfordert eine Lizenz oder eine 30-tägige Testversion |

> Kostenhinweis: Testversionen enden nach ihrem angegebenen Zeitraum. Geben Sie für Übungen keine Zahlungsdaten ein;
> nutzen Sie nur Testversionen und kostenlose Angebote.

## Wichtige Konzepte zur Wiederholung

- **Power Platform:** Low-Code-Werkzeuge für Apps (Power Apps), Automatisierung (Power Automate), Websites (Power
  Pages), Agenten (Copilot Studio) und Analyse (Power BI), die Dataverse, Konnektoren, AI Builder, Copilot und Power Fx
  gemeinsam nutzen.
- **Ersteller:** jede Person, die mit Power Platform baut, vom Fachanwender bis zum professionellen Entwickler.
- **Power Apps:** maßgeschneiderte Geschäfts-Apps für Mitarbeitende auf jedem Gerät; Canvas-Apps (freies Layout) und
  modellgesteuerte Apps (aus Dataverse-Daten erzeugt).
- **Power Automate:** Cloud-Flows (automatisiert, sofortig, geplant), Desktop-Flows (RPA für Desktop- und Altanwendungen)
  und Geschäftsprozessflows (geführte Phasen in modellgesteuerten Apps).
- **Dataverse:** verwalteter Cloud-Datenspeicher mit Tabellen, Sicherheitsrollen, Geschäftsregeln und Standardtabellen,
  gemeinsam genutzt von Apps, Flows und Dynamics 365.
- **Konnektor:** fertige Verbindung zu einem Dienst; Trigger starten Flows, Aktionen erledigen Arbeit. Standard oder
  Premium ist eine Lizenzkategorie; benutzerdefinierte Konnektoren kapseln eigene APIs; das lokale Datengateway erreicht
  interne Daten.
- **Power Pages:** Low-Code-Websites für Kunden und Partner auf Dataverse-Daten.
- **Copilot und generative KI:** Lösungen durch Beschreiben erstellen und ändern; Copilot nutzt nur Daten, auf die der
  Benutzer zugreifen darf, und Prompts werden ohne Zustimmung des Administrators nicht zum Training der zugrunde
  liegenden Modelle verwendet.
- **AI Builder:** vorgefertigte und benutzerdefinierte KI-Modelle (etwa zur Dokumentverarbeitung) in Apps und Flows.
- **Copilot Studio:** Low-Code-Werkzeug für KI-Agenten, die aus Wissen antworten, mit Tools handeln und in Kanälen wie
  Teams und Websites veröffentlicht werden.

## Abgedeckte Prüfungsinhalte (Microsoft PL-900 Skills Measured)

**Domäne 1: Beschreiben des Geschäftswerts von Microsoft Power Platform (5-10 %)**

- 1.1 Beschreiben des Geschäftswerts von Microsoft Power Platform-Diensten
