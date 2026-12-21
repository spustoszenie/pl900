# Flashcards (German, with the English card)

90 cards, grouped by module. The German side is what German students see; the English card is the reviewed source.

## Module 1

**C1** Welche fünf Produkte gehören zu Power Platform?

> Power Apps (Apps), Power Automate (Automatisierung), Power Pages (externe Websites), Copilot Studio (Agenten) und Power BI (Analyse).

English: What are the five Power Platform products? / Power Apps (apps), Power Automate (automation), Power Pages (external websites), Copilot Studio (agents) and Power BI (analytics).

**C2** Welche gemeinsamen Funktionen nutzen alle Power Platform-Produkte?

> Microsoft Dataverse, Konnektoren, Copilot und generative KI, AI Builder und die Formelsprache Power Fx.

English: Which shared capabilities do all Power Platform products use? / Microsoft Dataverse, connectors, Copilot and generative AI, AI Builder and the Power Fx formula language.

**C3** Was ist ein Ersteller (maker)?

> Jede Person, die mit Power Platform baut, von der Fachanwenderin, die den Prozess kennt, bis zum professionellen Entwickler.

English: What is a maker? / Anyone who builds with Power Platform, from a business user who knows the process to a professional developer.

**C4** Power Apps oder Power Pages: Wer nutzt das Ergebnis?

> Power Apps baut Apps für Mitarbeitende innerhalb der Organisation. Power Pages baut Websites für externe Besucher wie Kunden und Partner.

English: Power Apps vs Power Pages: who uses the result? / Power Apps builds apps for employees inside the organization. Power Pages builds websites for external visitors such as customers and partners.

**C5** Was tun Trigger und Aktionen eines Konnektors?

> Ein Trigger startet einen Flow, wenn etwas passiert, etwa ein neues Element. Eine Aktion führt einen Schritt aus, etwa eine Datei erstellen oder eine E-Mail senden.

English: What do connector triggers and actions do? / A trigger starts a flow when something happens, such as a new item. An action performs a step, such as creating a file or sending an email.

**C6** Wann brauchen Sie einen benutzerdefinierten Konnektor?

> Wenn eine API, etwa die eigene REST-API des Unternehmens, keinen vorgefertigten Konnektor hat. Sie beschreiben sie, zum Beispiel mit einer OpenAPI-Definition.

English: When do you need a custom connector? / When an API, such as the company's own REST API, has no prebuilt connector. You describe it, for example with an OpenAPI definition.

**C7** Was tut das lokale Datengateway?

> Es leitet Anfragen zwischen Clouddiensten und Daten im Unternehmensnetzwerk weiter und nutzt dabei nur ausgehende Verbindungen.

English: What does the on-premises data gateway do? / It relays requests between cloud services and data inside the company network, using outbound connections only.

**C8** Wie geht Copilot in Power Platform mit Ihren Daten um?

> Er nutzt nur Daten, auf die der Benutzer zugreifen darf. Prompts trainieren keine OpenAI-Modelle und Microsoft-Modelle nur mit Zustimmung des Administrators.

English: How does Copilot in Power Platform handle your data? / It uses only data the user may access. Prompts are not used to train OpenAI models, nor Microsoft models unless an admin opts in.

**C9** Prüfungsfalle: Bedeutet Premium, dass ein Konnektor besser ist oder von Microsoft stammt?

> Nein. Premium ist eine Lizenzkategorie. Benutzer einer App mit einem Premium-Konnektor wie Salesforce brauchen eine Premium-Lizenz.

English: Exam trap: Does premium mean a connector is better or made by Microsoft? / No. Premium is a licensing category. Users of an app with a premium connector, such as Salesforce, need premium licensing.

**C10** Prüfungsfalle: Wird Power BI in PL-900 als Fähigkeit geprüft?

> Nein. Power BI ist ein Power Platform-Produkt, aber die aktuellen Prüfungsinhalte prüfen es nicht. Erkennen Sie es als das Analyseprodukt.

English: Exam trap: Is Power BI tested as a skill on PL-900? / No. Power BI is a Power Platform product, but the current skills do not test it. Recognize it as the analytics product.

## Module 2

**C11** Was ergänzt Dataverse im Vergleich zu einer herkömmlichen Datenbank?

> Eine verwaltete Plattform mit Metadaten, Beziehungen, Geschäftslogik, rollenbasierter Sicherheit, Standardtabellen und direkter Nutzung durch Power Platform.

English: What does Dataverse add compared with a traditional database? / A managed platform with metadata, relationships, business logic, role-based security, standard tables and native use by Power Platform.

**C12** Was ist das Common Data Model?

> Gemeinsame Definitionen von Geschäftsentitäten wie Account, Contact und Case, sodass Dynamics 365, Power Apps und Power BI dieselben Daten nutzen.

English: What is the Common Data Model? / Shared definitions of business entities such as Account, Contact and Case, so Dynamics 365, Power Apps and Power BI use the same data.

**C13** Welche vier Dataverse-Tabellentypen gibt es?

> Standard (gängige Geschäftsdaten), Aktivität (zeitbezogen, etwa E-Mail oder Aufgabe), virtuell (externe Daten zur Laufzeit), elastisch (sehr große Mengen).

English: What are the four Dataverse table types? / Standard (common business data), activity (time-based, such as email or task), virtual (external data at runtime), elastic (very large volumes).

**C14** Tabellen im Besitz von Benutzer oder Team oder im Besitz der Organisation?

> Benutzer oder Team ermöglicht Sicherheit je Zeile. Organisation passt zu Referenzdaten. Der Besitz lässt sich nach dem Anlegen nicht mehr ändern.

English: User or team owned vs organization owned tables? / User or team owned rows allow per-row security. Organization owned suits reference data. Ownership cannot be changed after creation.

**C15** Wie entsteht eine 1:N-Beziehung?

> Durch eine Nachschlagespalte in der untergeordneten Tabelle. N:1 ist dieselbe Beziehung aus Sicht der untergeordneten Tabelle.

English: How is a one-to-many relationship created? / By adding a lookup column on the child table. Many-to-one is the same relationship seen from the child side.

**C16** Welche vier Formulartypen gibt es in modellgesteuerten Apps?

> Hauptformular (ganzer Datensatz), Schnellerfassung (Zeile schnell anlegen), Schnellansicht (verknüpfte Daten schreibgeschützt), Kartenformular (Kachel in Listen).

English: What are the four model-driven form types? / Main (full record), Quick Create (add a row fast), Quick View (read-only data from a related row), Card (compact tile in lists).

**C17** Welche Systemansicht legt die Spalten fest, die die Suche verwendet?

> Die Schnellsuche. Weitere Systemansichten sind Erweiterte Suche, Zugeordnet und Suche. Systemansichten erscheinen nicht in der Ansichtsauswahl.

English: Which system view defines the columns that search uses? / Quick Find. Other system views are Advanced Find, Associated and Lookup. System views do not appear in the view selector.

**C18** Was ist Power Fx?

> Die Low-Code-Formelsprache von Power Platform, angelehnt an Excel-Formeln. In Dataverse wird sie in Formelspalten und Low-Code-Plug-Ins verwendet.

English: What is Power Fx? / The low-code formula language of Power Platform, modeled on Excel formulas. In Dataverse it is used in formula columns and low-code plug-ins.

**C19** Prüfungsfalle: Welche Dataverse-Beziehung braucht eine zusätzliche Tabelle?

> N:N. Dataverse legt die verborgene Beziehungstabelle für Sie an. Eine 1:N-Beziehung braucht nur eine Nachschlagespalte.

English: Exam trap: Which Dataverse relationship needs an extra table? / Many-to-many. Dataverse creates the hidden intersect table for you. One-to-many only needs a lookup column.

**C20** Prüfungsfalle: Der einfachste Weg, Daten ohne Code zu prüfen?

> Eine Geschäftsregel (oder eine Formelspalte für berechnete Werte). Plug-Ins sind .NET-Code für professionelle Entwickler.

English: Exam trap: Simplest way to validate data without code? / A business rule (or a formula column for calculated values). Plug-ins are .NET code for professional developers.

## Module 3

**C21** Was ist eine Power Platform-Umgebung?

> Ein Container und eine Sicherheitsgrenze für Apps, Flows, Agenten und Daten, in einer Region, mit keiner oder einer Dataverse-Datenbank.

English: What is a Power Platform environment? / A container and security boundary for apps, flows, agents and data, in one region, with zero or one Dataverse database.

**C22** Welche Umgebungstypen gibt es?

> Standard (von allen genutzt, Experimente), Produktion (Geschäftslösungen), Sandbox (Entwicklung und Test), Testversion (30 Tage), Entwickler (persönlich).

English: What are the environment types? / Default (shared by all, experiments), production (business solutions), sandbox (dev and test, copy and reset), trial (30 days), developer (personal).

**C23** Dataverse-Zugriffsebenen von der engsten zur weitesten?

> Nichts, Benutzer, Unternehmenseinheit, Übergeordnet: Untergeordneter Konzernmandant, Organisation. Berechtigungen mehrerer Rollen addieren sich.

English: Dataverse access levels from narrowest to widest? / None, User, Business Unit, Parent: Child Business Units, Organization. Privileges from several roles add up.

**C24** Besitzerteam, Zugriffsteam oder Microsoft Entra-Gruppenteam?

> Besitzerteams besitzen Zeilen und haben Rollen. Zugriffsteams geben einzelne Datensätze frei. Entra-Gruppenteams übernehmen Mitglieder aus einer Entra-Gruppe.

English: Owner team vs access team vs Microsoft Entra group team? / Owner teams own rows and have roles. Access teams share single records. Entra group teams take members from an Entra group.

**C25** Was bewirkt die Sicherheit auf Spaltenebene?

> Ein Spaltensicherheitsprofil steuert, wer eine geschützte Spalte wie das Gehalt lesen, demaskiert lesen, aktualisieren oder erstellen darf. Systemadministratoren sind ausgenommen.

English: What does column-level security do? / A column security profile controls who may read, read unmasked, update or create a protected column such as salary. System Administrators are exempt.

**C26** Welche Konnektorgruppen haben Datenrichtlinien?

> Geschäftlich, Nicht geschäftlich und Blockiert. Eine App oder ein Flow darf geschäftliche und nicht geschäftliche Konnektoren nicht kombinieren.

English: What are the data policy connector groups? / Business, Non-business and Blocked. One app or flow cannot combine Business and Non-business connectors.

**C27** Verwaltete oder nicht verwaltete Lösungen?

> Nicht verwaltet ist die bearbeitbare Quelle in der Entwicklung. Verwaltet ist ein gesperrtes Paket für Test und Produktion, bereitgestellt über Pipelines.

English: Managed vs unmanaged solutions? / Unmanaged is the editable source in development. Managed is a locked package for test and production, deployed by pipelines.

**C28** Wo veröffentlicht Microsoft seine Informationen zu Datenschutz und Compliance?

> Im Microsoft Trust Center. Prüfberichte und Compliance-Dokumente stehen im Service Trust Portal.

English: Where does Microsoft publish its privacy and compliance information? / In the Microsoft Trust Center. Audit reports and compliance documents are in the Service Trust Portal.

**C29** Prüfungsfalle: Gibt die Freigabe einer App Zugriff auf ihre Dataverse-Daten?

> Nein. App-Zugriff und Datenzugriff sind getrennt. Benutzer brauchen zusätzlich eine Sicherheitsrolle, die Zugriff auf die Tabellen gewährt.

English: Exam trap: Does sharing an app give access to its Dataverse data? / No. App access and data access are separate. Users also need a security role that grants access to the tables.

**C30** Prüfungsfalle: Wer verwaltet eine Umgebung mit Dataverse-Datenbank?

> Ein Benutzer mit der Sicherheitsrolle Systemadministrator. Der Umgebungsadministrator gilt nur für Umgebungen ohne Dataverse.

English: Exam trap: Who administers an environment that has a Dataverse database? / A user with the System Administrator security role. Environment Admin applies only to environments without Dataverse.

## Module 4

**C31** Wann passt eine Canvas-App am besten?

> Wenn Sie volle Kontrolle über das Layout, Funktionen mobiler Geräte wie Kamera, GPS oder Barcodes oder mehrere Datenquellen in einer App brauchen.

English: When is a canvas app the best fit? / When you need full control of the layout, mobile device features such as camera, GPS or barcodes, or several data sources in one app.

**C32** Wann passt eine modellgesteuerte App am besten?

> Für komplexe verknüpfte Daten in Dataverse mit Geschäftsprozessflows, Dashboards und einer einheitlichen, reaktionsfähigen Oberfläche, die die Plattform erzeugt.

English: When is a model-driven app the best fit? / For complex related data in Dataverse with business process flows, dashboards and a consistent, responsive interface generated by the platform.

**C33** Aus welchen Komponenten besteht eine modellgesteuerte App?

> Formulare, Ansichten, Diagramme, Dashboards, Geschäftsprozessflows und Navigation (Siteübersicht und Seiten), zusammengesetzt im App-Designer.

English: Which components make up a model-driven app? / Forms, views, charts, dashboards, business process flows and navigation (site map and pages), assembled in the app designer.

**C34** Was sind Code-Apps?

> Web-Apps, die professionelle Entwickler in Code schreiben, etwa mit React, und auf Power Platform mit Konnektoren und Plattform-Governance ausführen.

English: What are code apps? / Web apps that professional developers write in code, such as React, and run on Power Platform with connectors and platform governance.

**C35** Was muss vorhanden sein, bevor Code-Apps genutzt werden können?

> Ein Administrator schaltet Code-Apps für die Umgebung ein, und die Benutzer brauchen Premium-Rechte für Power Apps wie Power Apps Premium.

English: What must be in place before code apps can be used? / An admin turns on code apps for the environment, and users need premium Power Apps rights such as Power Apps Premium.

**C36** Was ist ein Plan in Power Apps?

> Ein Lösungsentwurf aus einer Geschäftsbeschreibung in normaler Sprache: Anforderungen, Dataverse-Tabellen und ein Vorschlag für Apps, Flows und Agenten.

English: What is a plan in Power Apps? / A solution design generated from a plain-language business description: requirements, Dataverse tables and a proposal of apps, flows and agents.

**C37** Was erstellen die drei Plan-Agenten?

> Der Anforderungsagent listet Rollen und Anforderungen, der Datenagent schlägt Tabellen vor, der Lösungsagent schlägt Apps, Flows, Websites und Agenten vor.

English: What do the three plan agents produce? / The requirement agent lists user roles and needs, the data agent suggests tables, the solution agent proposes apps, flows, sites and agents.

**C38** Wo lassen sich Canvas-Apps einbetten?

> In Microsoft Teams, SharePoint-Seiten, Power BI-Berichte und modellgesteuerte Apps, zusätzlich zum Betrieb im Browser und auf Mobilgeräten.

English: Where can canvas apps be embedded? / In Microsoft Teams, SharePoint pages, Power BI reports and model-driven apps, besides running in a browser and on mobile.

**C39** Prüfungsfalle: Welche Datenquelle muss eine modellgesteuerte App verwenden?

> Nur Dataverse. Canvas-Apps können über Konnektoren viele Quellen nutzen, etwa SharePoint, Excel und SQL Server.

English: Exam trap: Which data source must a model-driven app use? / Dataverse only. Canvas apps can use many sources through connectors, such as SharePoint, Excel and SQL Server.

**C40** Prüfungsfalle: Sind Dynamics 365 Sales und Customer Service Canvas-Apps?

> Nein. Laut dem Training von Microsoft sind sie modellgesteuerte Apps auf Basis von Dataverse.

English: Exam trap: Are Dynamics 365 Sales and Customer Service canvas apps? / No. Microsoft's training says they are model-driven apps built on Dataverse.

## Module 5

**C41** Was ist das gemeinsame Muster beim Erstellen von Apps mit KI?

> Bedarf beschreiben, prüfen, was die KI vorschlägt, im Gespräch verfeinern, dann speichern, testen und freigeben.

English: What is the common pattern for building apps with AI? / Describe the need, review what AI proposes, refine it by conversation, then save, test and share.

**C42** Was erzeugt Copilot für eine Canvas-App?

> Zuerst Dataverse-Tabellen mit Beispieldaten, dann eine Canvas-App mit Bildschirmen zum Durchsuchen der Zeilen und zum Erstellen oder Bearbeiten.

English: What does Copilot generate for a canvas app? / First Dataverse tables with sample data, then a canvas app with screens to browse the rows and create or edit them.

**C43** Was erzeugt Power Apps für eine mit KI erstellte modellgesteuerte App?

> Formulare, Ansichten wie aktive und meine Zeilen sowie Navigation. Der Ersteller arbeitet im App-Designer für modellgesteuerte Apps weiter.

English: What does Power Apps generate for a model-driven app built with AI? / Forms, views such as active and my rows, and navigation. The maker continues in the model-driven app designer.

**C44** Was ist eine generative Seite?

> Ein Seitentyp im App-Designer für modellgesteuerte Apps, den ein KI-Agent aus der Beschreibung des Erstellers baut, etwa einen eigenen Übersichtsbildschirm.

English: What is a generative page? / A page type in the model-driven app designer that an AI agent builds from the maker's description, such as a custom summary screen.

**C45** Was ist die Vibe-Erfahrung in Power Apps?

> Eine KI-native Art zu bauen: Sie beschreiben die App, und die KI erzeugt Datenmodell, Logik und Oberfläche zusammen in einem Arbeitsbereich.

English: What is the vibe experience in Power Apps? / An AI-native way to build: describe the app and AI generates data model, logic and interface together in one workspace.

**C46** Was ist der Planmodus in der Vibe-Erfahrung?

> Ein Schritt, in dem die KI zeigt, was sie bauen oder ändern wird, und der Ersteller prüft und genehmigt es, bevor die KI die Änderungen vornimmt.

English: What is plan mode in the vibe experience? / A step where AI shows what it will build or change, and the maker reviews and approves it before AI makes the changes.

**C47** Was sind die Beispieldaten, die Copilot anlegt?

> Erfundene Zeilen, um die Tabellenstruktur zu prüfen. Ersetzen Sie sie durch echte Daten, bevor die App genutzt wird.

English: What is the sample data that Copilot creates? / Made-up rows for checking the table structure. Replace them with real data before the app is used.

**C48** Welche Voraussetzungen gelten für das Erstellen von Apps im Gespräch?

> Eine Dataverse-Datenbank in der Umgebung und eine Rolle, die Tabellen anlegen darf, etwa System Customizer.

English: Which requirements apply to building apps through conversation? / A Dataverse database in the environment and a role that can create tables, such as System Customizer.

**C49** Prüfungsfalle: Was baut Copilot zuerst, die App oder die Daten?

> Die Daten. Copilot schlägt zuerst Dataverse-Tabellen vor, und die App wird darauf aufgebaut.

English: Exam trap: With Copilot, which is built first: the app or the data? / The data. Copilot proposes Dataverse tables first, and the app is generated on top of them.

**C50** Prüfungsfalle: Nimmt die KI dem Ersteller die Verantwortung für die App ab?

> Nein. Der Ersteller prüft Datentypen und Beziehungen, ersetzt Beispieldaten, legt Sicherheitsrollen fest und testet mit echten Benutzern.

English: Exam trap: Does AI remove the maker's responsibility for the app? / No. The maker checks data types and relationships, replaces sample data, sets security roles and tests with real users.

## Module 6

**C51** Welche drei Arten von Cloud-Flows gibt es?

> Automatisiert (startet bei einem Ereignis), sofortig (eine Person startet ihn), geplant (läuft zu einer festen Zeit oder in einem Intervall).

English: What are the three cloud flow types? / Automated (starts on an event), instant (a person starts it), scheduled (runs at a set time or interval).

**C52** Was sind Desktop-Flows?

> Die RPA von Power Automate: Sie automatisieren Arbeit über die Benutzeroberfläche eines Computers, für ältere Apps und Websites ohne API.

English: What are desktop flows? / Power Automate's RPA: they automate work through a computer's user interface, for legacy apps and websites without an API.

**C53** Beaufsichtigte oder unbeaufsichtigte Desktop-Flows?

> Beaufsichtigt läuft, während ein Benutzer angemeldet ist. Unbeaufsichtigt läuft im Hintergrund auf einem Computer ohne angemeldeten Benutzer.

English: Attended vs unattended desktop flows? / Attended runs while a user is signed in. Unattended runs in the background on a machine without a signed-in user.

**C54** Welche Genehmigungsarten gibt es?

> Jeder muss genehmigen, Zuerst antworten, benutzerdefinierte Antworten (auf alle oder eine warten) und die sequenzielle Genehmigung in fester Reihenfolge.

English: What are the approval types? / Everyone must approve, first to respond, custom responses (wait for all or one) and sequential approval in a set order.

**C55** Wo können genehmigende Personen antworten?

> In einer Outlook-E-Mail, in Microsoft Teams (App Genehmigungen oder Karte im Chat) oder im Genehmigungsbereich von Power Automate.

English: Where can approvers respond? / In an Outlook email, in Microsoft Teams (Approvals app or a chat card) or in the Power Automate approvals center.

**C56** Wie erhält ein Flow die Antworten aus Microsoft Forms?

> Der Trigger „Wenn eine neue Antwort übermittelt wird“ startet den Flow, und die Aktion „Abrufen von Antwortdetails“ gibt die Antworten zurück.

English: How does a flow get Microsoft Forms answers? / The trigger When a new response is submitted starts the flow, and the action Get response details returns the answers.

**C57** Wie funktioniert die Dokumentverarbeitung von AI Builder in einem Flow?

> Modell mit mindestens fünf Beispieldokumenten gleichen Layouts trainieren, „Dokumente verarbeiten“ in einen Cloud-Flow einfügen, extrahierte Felder nutzen.

English: How does AI Builder document processing work in a flow? / Train a model with at least five sample documents of the same layout, add Process documents to a cloud flow, then use the extracted fields.

**C58** Welche SharePoint-Trigger und -Aktionen sind in Flows häufig?

> Trigger: Element erstellt, geändert oder gelöscht, Datei erstellt. Aktionen: Element erstellen, Element aktualisieren, Elemente abrufen.

English: Which SharePoint triggers and actions are common in flows? / Triggers: when an item is created, modified or deleted, when a file is created. Actions: create item, update item, get items.

**C59** Prüfungsfalle: Wann sollten Sie einen Desktop-Flow wählen?

> Nur wenn die Arbeit über eine Benutzeroberfläche laufen muss. Hat das System einen Konnektor oder eine API, verwenden Sie einen Cloud-Flow.

English: Exam trap: When should you choose a desktop flow? / Only when the work must go through a user interface. If the system has a connector or API, use a cloud flow.

**C60** Prüfungsfalle: Zwei Personen müssen beide zustimmen. Welche Genehmigungsart?

> Jeder muss genehmigen. Bei Zuerst antworten würde eine Person allein entscheiden.

English: Exam trap: Two people must both approve. Which approval type? / Everyone must approve. First to respond would let one person decide alone.

## Module 7

**C61** Aus welchen Teilen besteht ein Cloud-Flow?

> Ein Trigger, Aktionen der Reihe nach, Verbindungen, dynamischer Inhalt (Ausgaben früherer Schritte) und Ausdrücke.

English: What are the parts of a cloud flow? / One trigger, actions in order, connections, dynamic content (outputs of earlier steps) and expressions.

**C62** Abruftrigger oder Webhook-Trigger?

> Ein Abruftrigger prüft den Dienst in einem Intervall. Ein Webhook-Trigger wird vom Dienst benachrichtigt, wenn das Ereignis eintritt.

English: Polling vs webhook trigger? / A polling trigger checks the service at an interval. A webhook trigger is notified by the service when the event happens.

**C63** Wozu dienen Triggerbedingungen?

> Sie filtern Ereignisse, bevor der Flow läuft, etwa nur E-Mails mit Anlage, und vermeiden so Ausführungen, die nichts tun.

English: What are trigger conditions for? / They filter events before the flow runs, such as only emails with an attachment, which avoids runs that do nothing.

**C64** Bedingung, Switch, Auf jedes anwenden, Ausführen bis?

> Bedingung: Ja- oder Nein-Pfad. Switch: einer von mehreren Pfaden. Auf jedes anwenden: einmal pro Element. Ausführen bis: wiederholen, bis wahr.

English: Condition, Switch, Apply to each, Do until? / Condition: yes or no path. Switch: one of several paths. Apply to each: once per item. Do until: repeat until true.

**C65** Wie beheben Sie Fehler in einem Cloud-Flow?

> Testen führt den Flow aus, der Ausführungsverlauf zeigt Ein- und Ausgaben jedes Schritts, und die Flowprüfung findet Probleme vor dem Speichern.

English: How do you troubleshoot a cloud flow? / Test runs the flow, run history shows each step's inputs and outputs, and the flow checker finds problems before saving.

**C66** In welcher Sprache werden Ausdrücke von Cloud-Flows geschrieben?

> In der Workflow Definition Language, zum Beispiel utcNow() für das aktuelle Datum und die Uhrzeit. Nicht in Power Fx.

English: In which language are cloud flow expressions written? / The Workflow Definition Language, for example utcNow() for the current date and time. Not in Power Fx.

**C67** Wie beschreiben Sie Copilot einen Cloud-Flow?

> Mit „Wenn X passiert, tue Y“, den Diensten, Bedingungen und Daten. Prüfen Sie die Verbindungen und testen Sie, bevor Sie ihn einschalten.

English: How do you describe a cloud flow to Copilot? / Use "when X happens, do Y", name the services, spell out conditions and data. Review the connections and test before turning it on.

**C68** Was kann Copilot in Power Automate für Desktop?

> Flows aus einer Beschreibung erstellen, mit „Einen Schritt hinzufügen“ Schritte ergänzen, Produktfragen beantworten sowie Aktionen und Unterflows zusammenfassen.

English: What can Copilot in Power Automate for desktop do? / Create flows from a description, add steps with Add a step that, answer product questions and summarize actions and subflows.

**C69** Prüfungsfalle: Wie viele Trigger hat ein Cloud-Flow?

> Genau einen. „Senden einer E-Mail“ ist eine Aktion; „Wenn eine neue E-Mail eintrifft“ ist ein Trigger.

English: Exam trap: How many triggers does a cloud flow have? / Exactly one. Send an email is an action; When a new email arrives is a trigger.

**C70** Prüfungsfalle: Zeichnet Copilot Browserschritte eines Desktop-Flows selbst auf?

> Nein. Copilot lässt einen Aufzeichnungsplatzhalter, den der Ersteller mit dem Rekorder ergänzt oder entfernt.

English: Exam trap: Does Copilot record browser steps of a desktop flow by itself? / No. Copilot leaves a recording placeholder that the maker completes with the recorder or removes.

## Module 8

**C71** Aus welchen Teilen besteht ein Copilot Studio-Agent?

> Anweisungen (Rolle und Regeln), Wissen (Inhalte zum Antworten), Tools (Aktionen), Themen (feste Pfade) und Kanäle (wo Benutzer chatten).

English: What are the parts of a Copilot Studio agent? / Instructions (role and rules), knowledge (content to answer from), tools (actions), topics (fixed paths) and channels (where users chat).

**C72** Konversationsagenten oder autonome Agenten?

> Konversationsagenten antworten und handeln, während eine Person mit ihnen spricht. Autonome Agenten handeln selbstständig bei Ereignissen oder nach Zeitplan.

English: Conversational vs autonomous agents? / Conversational agents answer and act while a person talks to them. Autonomous agents act on events or schedules on their own.

**C73** Was bewirkt die generative Orchestrierung?

> Sie ist standardmäßig eingeschaltet und lässt das Modell Wissen, Tools und Themen zur Laufzeit wählen, anhand ihrer Namen und Beschreibungen.

English: What does generative orchestration do? / It is on by default and lets the model choose knowledge, tools and topics at runtime, based on their names and descriptions.

**C74** Bei welchen Wissensquellen müssen sich Benutzer anmelden?

> SharePoint, Dataverse und Unternehmensdaten über Konnektoren, damit der Agent nur erlaubte Inhalte nutzt. Öffentliche Websites und Uploads nicht.

English: Which knowledge sources need users to sign in? / SharePoint, Dataverse and enterprise data through connectors, so the agent only uses content the user may see. Public websites and uploads do not.

**C75** Welche Tooltypen kann ein Agent nutzen?

> Vorgefertigte und benutzerdefinierte Konnektoren, Agent-Flows, Prompts, REST-APIs, MCP-Server und Computerverwendung.

English: Which tool types can an agent use? / Prebuilt and custom connectors, agent flows, prompts, REST APIs, MCP servers and computer use.

**C76** Was ist ein MCP-Server für einen Agenten?

> Ein Server mit dem offenen Model Context Protocol, der Tools und Ressourcen veröffentlicht. Sie erscheinen automatisch. Erfordert generative Orchestrierung.

English: What is an MCP server for an agent? / A server using the open Model Context Protocol that publishes tools and resources. They appear in the agent automatically. Needs generative orchestration.

**C77** Welche Authentifizierungsoptionen hat ein Agent?

> Mit Microsoft authentifizieren (Standard, Benutzer der Organisation), Keine Authentifizierung (jeder mit Link), Manuell authentifizieren (andere Anbieter).

English: What are the agent authentication options? / Authenticate with Microsoft (default, organization users), no authentication (anyone with the link) and authenticate manually (other providers).

**C78** Was muss passieren, nachdem Sie einen Agenten geändert haben?

> Ihn erneut veröffentlichen. Benutzer erhalten die neue Version in einem neuen Gespräch; in Teams können sie „start over“ eingeben.

English: What must happen after you change an agent? / Publish it again. Users get the new version in a new conversation; in Teams they can type start over.

**C79** Prüfungsfalle: Wissen oder Tools?

> Wissen dient dem Antworten: Der Agent liest Inhalte. Tools dienen dem Handeln: Der Agent ändert etwas oder holt aktuelle Daten.

English: Exam trap: Knowledge or tools? / Knowledge is for answering: the agent reads content. Tools are for acting: the agent changes something or fetches live data.

**C80** Prüfungsfalle: Ist die Demo-Website ein Produktionskanal?

> Nein. Sie ist für Tester und Stakeholder vor dem Livegang gedacht. Kunden nutzen eine benutzerdefinierte Website.

English: Exam trap: Is the demo website a production channel? / No. It is for testers and stakeholders before go-live. Customers use a custom website.

## Module 9

**C81** Überwachung oder Auswertung?

> Die Überwachung betrachtet echte Gespräche nach der Veröffentlichung. Die Auswertung testet vorbereitete Fragen vor der Veröffentlichung und nach Änderungen.

English: Monitoring vs evaluation? / Monitoring looks at real conversations after publishing. Evaluation tests a prepared set of questions before publishing and after changes.

**C82** Welche Sitzungsergebnisse zeigt die Monitor-Seite?

> Resolved (gelöst), Escalated (an einen Menschen übergeben) und Abandoned (abgebrochen). Eine Sitzung endet nach 30 Minuten Inaktivität.

English: What are the session outcomes on the Monitor page? / Resolved, escalated (handed to a human) and abandoned. A session ends after 30 minutes of inactivity.

**C83** Wann zeigt die Monitor-Seite aktive Benutzer?

> Nur wenn der Agent eine Anmeldung verlangt, weil er wissen muss, wer jeder Benutzer ist.

English: When does the Monitor page show active users? / Only when the agent requires users to sign in, because it must know who each user is.

**C84** Welche Rollen geben Zugriff auf die Analysen eines Agenten?

> Analytics Viewer gibt Lesezugriff auf die Monitor-Seite. Für Transkripte ist zusätzlich Bot Transcript Viewer nötig, die nur Administratoren vergeben.

English: Which roles give access to agent analytics? / Analytics Viewer gives view-only access to the Monitor page. Reading transcripts also needs the Bot Transcript Viewer role, which only admins grant.

**C85** Was ist das Agenteninventar des Copilot Agent Kit?

> Eine Ansicht eines separat installierten Toolkits, die Administratoren alle benutzerdefinierten Agenten des Mandanten und ihre genutzten Funktionen zeigt.

English: What is the Copilot Agent Kit agent inventory? / A separately installed toolkit view that gives admins a tenant-wide list of all custom agents and the features they use.

**C86** Was sind Testfälle und Testsätze?

> Ein Testfall ist eine Frage mit optionaler erwarteter Antwort. Ein Testsatz für einzelne Antworten enthält bis zu 100 Fälle, generiert, importiert oder geschrieben.

English: What are test cases and test sets? / A test case is a question with an optional expected answer. A single-response test set holds up to 100 cases, generated, imported or written.

**C87** Welche Auswertungsmethoden gibt es?

> Antwortqualität (Standard), Inhaltssicherheit, Bedeutungs-, Text- und exakte Übereinstimmung, Schlüsselwortabgleich, Toolverwendung und benutzerdefinierte Methoden.

English: Which evaluation methods exist? / Answer quality (default), content safety, meaning, text, exact and keyword match, tool use and custom methods.

**C88** Welche Ergebnisse liefert eine Auswertung?

> Jeder Fall erhält Bestanden, Nicht bestanden, Ungültig oder Fehler, der Satz eine Bestehensquote. Zwei Ausführungen lassen sich vergleichen. Aufbewahrung 89 Tage.

English: What results does an evaluation give? / Each case gets pass, fail, invalid or error, and the set gets a pass rate. Two runs can be compared. Results are kept 89 days.

**C89** Prüfungsfalle: Testbereich, Auswertung oder Überwachung?

> Testbereich: manueller Versuch beim Bauen. Auswertung: wiederholbare Testsätze. Überwachung: echte Nutzung nach der Veröffentlichung.

English: Exam trap: Test pane, evaluation or monitoring? / Test pane: manual trial while building. Evaluation: repeatable test sets. Monitoring: real usage after publishing.

**C90** Prüfungsfalle: Wie testen Sie, dass ein Agent eine Anfrage richtig ablehnt?

> Mit einer benutzerdefinierten Testmethode, die die Ablehnung festlegt. Die Antwortqualität kann eine Ablehnung markieren, weil sie prüft, ob der Agent geantwortet hat.

English: Exam trap: How do you test that an agent correctly declines a request? / With a custom test method that defines the refusal. Answer quality can flag a refusal, because it checks whether the agent attempted an answer.
