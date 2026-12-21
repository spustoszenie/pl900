# Power Apps: App-Typen und Anwendungsfälle

*Wiederholung aus Modul 1: Power Apps erstellt eigene Geschäfts-Apps für Mitarbeitende auf Smartphone, Tablet und im
Browser.*

Power Apps bietet mehrere Wege, eine App zu bauen. Sie unterscheiden sich darin, **wer baut**, **wo die Daten liegen** und
**wie viel Kontrolle** Sie über den Bildschirm haben. Den passenden Weg zu wählen ist die wichtigste Prüfungsfähigkeit in
diesem Modul.

| App-Typ | Ausgangspunkt | Erstellt von | Daten |
|---|---|---|---|
| Canvas-App | Ein leerer Bildschirm, den Sie gestalten | Ersteller, Citizen Developers | Viele Quellen über Konnektoren |
| Modellgesteuerte App | Das Datenmodell in Dataverse | Ersteller, Business Analysts | Nur Dataverse |
| Code-App | Code im Editor eines Entwicklers | Professionelle Entwickler | Power Platform-Datenquellen und Konnektoren, aus dem Code aufgerufen |
| Plan (mit Plan-Agenten) | Eine Beschreibung des Geschäftsproblems | Jede Person, die das Problem kennt | Schlägt Dataverse-Tabellen vor, dann Apps, Flows und Agenten |

## Canvas-Apps

Eine **Canvas-App** beginnt mit einem leeren Bildschirm, wie eine Folie in PowerPoint. Sie platzieren Steuerelemente
(Textfelder, Schaltflächen, Kataloge, Formulare, Bilder, eine Kamera) genau dort, wo Sie sie haben wollen, und schreiben
die Logik in **Power Fx**, der an Excel angelehnten Formelsprache
(Learn: Canvas-Apps,
Übersicht über Canvas-Apps).

**Worin Canvas-Apps stark sind:**

- **Volle Kontrolle über das Layout.** Jedes Pixel gehört Ihnen, Sie können also einen einfachen, aufgabenbezogenen
  Bildschirm gestalten.
- **Viele Datenquellen in einer App.** Eine Canvas-App kann gleichzeitig SharePoint, Excel in OneDrive, SQL Server,
  Dataverse und Salesforce lesen, über Konnektoren.
- **Mobil- und Gerätefunktionen.** Kamera, GPS-Standort, Barcode-Scan und Unterschriften machen Canvas-Apps zur
  natürlichen Wahl für den Außendienst.
- **Läuft fast überall.** Im Browser, unter Windows, iOS und Android sowie eingebettet in Microsoft Teams,
  SharePoint-Seiten, Power BI-Berichte und modellgesteuerte Apps.
- **Schneller Start aus Daten.** Power Apps kann aus einer vorhandenen Tabelle oder Liste eine funktionsfähige App erzeugen.
  Das Bildschirmlayout hängt von der App-Vorlage in der Umgebung ab, zum Beispiel ein reaktionsfähiger Bildschirm zum
  Durchsuchen und Bearbeiten.

**Was Sie beachten sollten:**

- Sie gestalten das Layout, also gestalten Sie auch für unterschiedliche Bildschirmgrößen.
- Es gibt keine integrierten Geschäftsprozessflows; geführte Phasen sind eine Funktion modellgesteuerter Apps.

**Anwendungsfälle laut Microsoft:** Inspektionen vor Ort mit Fotos, Unterschriften und GPS; Serviceanfragen an IT und
Facility Management; Bestandsprüfungen auf dem Smartphone; Veranstaltungs- und Projektverfolgung; Werkzeuge für Kunden,
eingebettet in Teams oder SharePoint.

**Praxisbeispiel:** Eine Supermarktkette möchte, dass das Filialpersonal beschädigte Ware meldet. Mit einer Canvas-App
auf dem Smartphone scannt eine Mitarbeiterin den Barcode, macht ein Foto, wählt einen Grund aus und sendet die Meldung ab.
Die Daten landen in einer SharePoint-Liste, die der Regionalleiter bereits nutzt. Einfacher Bildschirm, mobil, Kamera und
Barcode: eine typische Canvas-App.

## Modellgesteuerte Apps

Eine **modellgesteuerte App** (model-driven app) beginnt mit dem **Datenmodell** in Dataverse: Tabellen, Spalten,
Beziehungen und Geschäftsregeln. Sie wählen, welche Tabellen und Komponenten enthalten sind, und Power Apps erzeugt die
Benutzeroberfläche für Sie. Microsoft schlägt vor, den Namen als „vom Datenmodell gesteuert“ zu lesen
(Learn: modellgesteuerte Apps,
Übersicht über modellgesteuerte Apps).

*Wiederholung aus Modul 2: Formulare, Ansichten, Geschäftsregeln und Geschäftsprozessflows werden an Dataverse-Tabellen
definiert.*

Eine modellgesteuerte App wird im **App-Designer** (app designer) aus diesen Komponenten zusammengesetzt:

| Komponente | Was sie dem Benutzer bietet |
|---|---|
| Formulare | Eine Zeile anzeigen und bearbeiten |
| Ansichten | Listen von Zeilen, gefiltert und sortiert |
| Diagramme und Dashboards | Visuelle Zusammenfassungen der Daten |
| Geschäftsprozessflows | Geführte Phasen wie qualifizieren, anbieten, abschließen |
| Navigation (Siteübersicht und Seiten) | Das Menü, das den Benutzer zu jedem Bereich der App führt |

**Worin modellgesteuerte Apps stark sind:**

- **Einheitliche, reaktionsfähige und barrierefreie Oberfläche ab Werk.** Jede modellgesteuerte App sieht gleich aus und
  verhält sich gleich, auf dem Desktop und mobil, ohne Layoutarbeit.
- **Komplexe Daten und Prozesse.** Viele verknüpfte Tabellen, Navigation zwischen verknüpften Zeilen und geführte
  Prozesse.
- **Sicherheit aus Dataverse.** Sicherheitsrollen, Unternehmenseinheiten sowie Sicherheit auf Zeilen- und Spaltenebene
  gelten automatisch.
- **Einfach zwischen Umgebungen zu verschieben**, in Lösungen.

**Was Sie beachten sollten:**

- **Nur Dataverse.** Ohne Dataverse-Datenmodell lässt sich keine modellgesteuerte App bauen.
- **Weniger Kontrolle über das Layout.** Der Bildschirm ergibt sich aus den Komponenten; Sie passen an, statt zu
  gestalten.

**Anwendungsfälle laut Microsoft:** Kundenbeziehungsmanagement (Konten, Kontakte, Verkaufschancen), Fall- und
Störungsmanagement, Einsatzplanung im Außendienst, Onboarding von Mitarbeitenden, Projektmanagement und
Management-Dashboards. Dynamics 365 Sales, Customer Service und Field Service sind selbst modellgesteuerte Apps.

**Praxisbeispiel:** Eine Versicherung bearbeitet Schadensfälle über Aufnahme, Bewertung, Genehmigung und Auszahlung,
wobei jeder Schaden mit einem Kunden, einer Police und mehreren Dokumenten verknüpft ist. Eine modellgesteuerte App mit
einem Geschäftsprozessflow führt die Sachbearbeitung durch die Phasen, und die Leitung der Schadenabteilung nutzt ein
Dashboard der offenen Schäden nach Phase. Viele verknüpfte Tabellen und ein fester Prozess: eine typische
modellgesteuerte App.

***Prüfungsfalle***
> Betont die Anforderung ein eigenes, pixelgenaues Layout, Funktionen mobiler Geräte oder viele unterschiedliche
> Datenquellen, wählen Sie eine Canvas-App. Betont sie komplexe verknüpfte Daten in Dataverse, eine einheitliche
> Oberfläche, Geschäftsprozessflows oder Dashboards, wählen Sie eine modellgesteuerte App.

## Code-Apps

**Code-Apps** (code apps) sind eigene Web-Apps, die **professionelle Entwickler** in Code schreiben und dann auf Power
Platform ausführen
(Learn: Code-Apps,
Übersicht über Code-Apps).

- **Außerhalb des Maker-Portals erstellt:** Der Entwickler arbeitet in einem Editor wie Visual Studio Code, mit HTML,
  TypeScript oder JavaScript und Frameworks wie React, Vue oder Angular, verwaltet den Code in Git und veröffentlicht mit
  der Power Platform CLI.
- **Nutzt Power Platform-Daten:** Die App ruft aus ihrem Code Konnektoren und Power Platform-Datenquellen auf, mit
  Anmeldung über Microsoft Entra.
- **Behält die Plattform-Governance:** Freigabegrenzen, bedingter Zugriff (Conditional Access), Datenrichtlinien und
  lösungsbasierte ALM gelten wie für andere Power Apps.

Von Microsoft genannte Voraussetzungen (Stand: 2026-12-20): Ein Administrator schaltet Code-Apps für die Umgebung im
Power Platform admin center ein, und Benutzer einer Code-App brauchen Premium-Rechte für Power Apps: eine Power Apps
Premium-Lizenz oder eine andere passende Option wie nutzungsbasierte Bezahlung (Pay-as-you-go), einen App Pass oder eine
Dynamics 365-Lizenz mit Nutzungsrechten für Power Apps.

**Anwendungsfälle laut Microsoft:** Apps, die eine vollständig eigene Benutzeroberfläche brauchen, eine vorhandene
React-, Angular- oder Vue-Web-App auf die Plattform bringen, und entwicklergeführte Projekte mit Code-Review und CI/CD.

**Praxisbeispiel:** Ein Logistikunternehmen hat bereits ein internes React-Dashboard für die Routenplanung. Als
Canvas-App neu gebaut, ginge die eigene Kartenansicht verloren. Als Code-App behalten die Entwickler ihren Code und ihre
Werkzeuge, verbinden sich über Konnektoren mit Dataverse und SQL Server, und die App unterliegt denselben Power
Platform-Richtlinien wie jede andere App.

## Pläne und Plan-Agenten

Ein **Plan** ist der Ausgangspunkt von Power Apps für eine ganze Geschäftslösung. Sie beschreiben das Geschäftsproblem in
normaler Sprache, optional mit Bildern wie einem Prozessdiagramm oder einem Screenshot einer alten App, und die KI macht
daraus einen Plan
(Übersicht über Pläne).

Der Plan wird von **Plan-Agenten** (plan agents) erstellt, KI-Assistenten, die jeweils einen Teil der Arbeit übernehmen
(Einen Plan erstellen):

| Plan-Agent | Was er erstellt |
|---|---|
| Anforderungsagent (Requirement agent) | Benutzerrollen und ihre Anforderungen, aus Ihrer Beschreibung |
| Datenagent (Data agent) | Vorgeschlagene Dataverse-Tabellen mit Spalten, Datentypen und Beziehungen |
| Lösungsagent (Solution agent) | Ein Vorschlag für Technologien: Canvas- und modellgesteuerte Apps, Power Automate-Flows, Power Pages-Websites, Copilot Studio-Agenten |

Sie prüfen und bearbeiten, was jeder Agent vorschlägt, speichern die Tabellen und erstellen dann aus dem Plan die Apps,
Flows und Agenten. Das Ergebnis ist eine Power Platform-Lösung.

Pläne sind allgemein verfügbar und standardmäßig eingeschaltet. Von Microsoft genannte Voraussetzungen (Stand:
2026-12-20): eine Dataverse-Datenbank in der Umgebung und eine Erstellerrolle, die Tabellen anlegen darf, etwa System
Customizer.

**Geschäftswert:** Ein Plan verbindet das Geschäftsproblem mit der Technologiewahl. Eine Prozessverantwortliche, die
nicht weiß, ob sie eine App, einen Flow oder einen Agenten braucht, erhält einen strukturierten Vorschlag, und die IT
erhält dokumentierte Anforderungen und ein Datenmodell zur Prüfung.

**Praxisbeispiel:** Ein Operations-Manager beschreibt: „Mitarbeitende fordern Firmenwagen an, Vorgesetzte genehmigen, das
Fuhrparkteam gibt die Schlüssel aus und erfasst den Kilometerstand.“ Der Anforderungsagent listet drei Rollen
(Mitarbeitende, Vorgesetzte, Fuhrparkteam) und ihre Anforderungen auf. Der Datenagent schlägt Tabellen für Fahrzeuge,
Buchungen und Kilometerstände vor. Der Lösungsagent schlägt eine Canvas-App für Mitarbeitende, eine modellgesteuerte App
für das Fuhrparkteam und einen Flow für die Genehmigungen durch Vorgesetzte vor.

## Den passenden App-Typ wählen

| Szenario | Beste Wahl |
|---|---|
| Techniker füllen auf einem Tablet eine Checkliste mit Fotos aus | Canvas-App |
| Eine App kombiniert eine SharePoint-Liste, eine Excel-Datei und SQL Server-Daten | Canvas-App |
| Das Backoffice verwaltet Fälle mit Phasen, verknüpften Datensätzen und Dashboards | Modellgesteuerte App |
| Die Sicherheit soll automatisch Dataverse-Rollen und Unternehmenseinheiten folgen, mit einer Standardoberfläche | Modellgesteuerte App |
| Entwickler bringen eine vorhandene React-App auf Power Platform | Code-App |
| Eine Prozessverantwortliche hat ein Geschäftsproblem und weiß nicht, welche Werkzeuge sie nutzen soll | Plan |

## Praktische Übungen

Optionale, empfohlene Übungen.

| Übung | Was Sie tun | Voraussetzungen laut Seite |
|---|---|---|
| Microsoft Learn: Einheiten zu Canvas-Apps, modellgesteuerten Apps und Code-Apps | Die offiziellen Einheiten zu den drei App-Typen lesen | Kostenlose Leseeinheiten |
| Microsoft Learn: Umwandeln von Geschäftsideen in Power Platform-Lösungen mit Plänen | Nachvollziehen, wie aus einer Geschäftsbeschreibung ein Plan entsteht | Kostenlos; 8 Einheiten; laut Seite vorausgesetzt: eine Power Apps-Umgebung mit einer Dataverse-Datenbank |

> Kostenhinweis: Nutzen Sie für praktische Schritte eine Testumgebung. Pläne und Dataverse brauchen eine Umgebung mit
> einer Dataverse-Datenbank.

## Wichtige Konzepte zur Wiederholung

- **Canvas-App:** leere Gestaltungsfläche, volle Kontrolle über das Layout, Power Fx, viele Datenquellen über Konnektoren,
  Gerätefunktionen (Kamera, GPS, Barcode), einbettbar in Teams, SharePoint und Power BI; Bildschirmgrößen sind Ihre
  Aufgabe.
- **Modellgesteuerte App:** aus dem Dataverse-Datenmodell erzeugt; Formulare, Ansichten, Diagramme, Dashboards,
  Geschäftsprozessflows und Navigation; ab Werk reaktionsfähig und einheitlich; nur Dataverse; weniger Kontrolle über das
  Layout.
- **Code-App:** professionelle Entwickler schreiben eine Web-App in Code (React, Vue, Angular, TypeScript),
  veröffentlichen sie auf Power Platform und nutzen Konnektoren; die Plattform-Governance gilt weiter; der Administrator
  muss sie einschalten; Premium-Lizenz für Benutzer.
- **Plan:** ein Geschäftsproblem beschreiben; Plan-Agenten erstellen Anforderungen (Anforderungsagent), Dataverse-Tabellen
  (Datenagent) und einen Technologievorschlag (Lösungsagent); Sie prüfen, speichern und erstellen die Apps, Flows und
  Agenten.
- **Auswahl:** Layout und gemischte Quellen sprechen für Canvas; komplexe Dataverse-Daten und Prozesse für
  modellgesteuert; vorhandener Code und professionelle Entwickler für Code-Apps; ein unklares Geschäftsproblem für einen
  Plan.

## Abgedeckte Prüfungsinhalte (Microsoft PL-900 Skills Measured)

**Domäne 3: Veranschaulichen der Funktionen von Power Apps (20-25 %)**

- 3.1 Beschreiben Sie Power Apps Funktionen und Anwendungsfälle
