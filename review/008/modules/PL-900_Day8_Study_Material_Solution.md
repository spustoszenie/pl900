# Agenten in Copilot Studio erstellen

*Wiederholung aus Modul 1: In Copilot Studio erstellen Ersteller KI-Agenten, die aus Wissen antworten, mit Tools handeln
und in Kanälen wie Teams und Websites veröffentlicht werden.*

## Was ein Agent ist

Ein **Agent** ist ein KI-gestützter Assistent, der ein Gespräch führen, Informationen nachschlagen und **handeln** kann.
Ein klassischer Chatbot folgt einem festen Skript; ein Agent nutzt ein Sprachmodell, um die Anfrage zu verstehen, zu
entscheiden, was zu tun ist, und die Antwort in natürlicher Sprache zu formulieren
(Learn: Anwendungsfälle für Agenten).

Ein Agent in Copilot Studio besteht aus wenigen Teilen
(Was ist Copilot Studio?):

| Teil | Was er tut | Beispiel |
|---|---|---|
| Anweisungen | Beschreiben Rolle, Ton und Regeln des Agenten in normaler Sprache | „Sie helfen Mitarbeitenden bei HR-Richtlinien. Antworten Sie immer höflich. Geben Sie nie Rechtsberatung.“ |
| Wissen | Quellen, die der Agent durchsucht, um Fragen zu beantworten | Die HR-Richtlinienseite in SharePoint |
| Tools | Aktionen, die der Agent ausführen kann | Über einen Konnektor einen Urlaubsantrag anlegen |
| Themen (Topics) | Feste Gesprächspfade für Situationen, die immer gleich ablaufen müssen | Eine Begrüßung oder eine Eskalation an einen Menschen |
| Kanäle | Wo Benutzer mit dem Agenten sprechen | Microsoft Teams, eine Unternehmenswebsite |

Ein neuer Agent kann mit einer **Beschreibung in normaler Sprache** beginnen, was er tun soll, bis zu 1.024 Zeichen
(Einen Agenten erstellen, Stand:
2026-12-20); Copilot Studio entwirft die Einrichtung, und Sie prüfen und passen Anweisungen, Wissen und Tools an. Vor dem Veröffentlichen **testen** Sie ihn im Testbereich.

Die **generative Orchestrierung** (generative orchestration) ist für neue Agenten standardmäßig eingeschaltet. Damit entscheidet das Sprachmodell zur Laufzeit, welche Wissensquelle, welches Tool oder welches
Thema es für jede Anfrage nutzt, anhand ihrer Namen und Beschreibungen. Deshalb sind gute Beschreibungen wichtig
(Tools hinzufügen).

## Anwendungsfälle für Agenten

Microsoft teilt Agenten in zwei Kategorien ein:

| Kategorie | Wie sie funktioniert | Beispiele von Microsoft |
|---|---|---|
| Konversationsagenten | Eine Person fragt, der Agent antwortet oder handelt im Gespräch | HR-Self-Service, IT-Helpdesk, Kundenservice, Vertriebsunterstützung, Wissenssuche |
| Autonome Agenten | Der Agent handelt selbstständig, ausgelöst durch ein Ereignis oder einen Zeitplan, ohne dass eine Person jeden Schritt startet | Lead-Qualifizierung, Vertragsbearbeitung, Bearbeitung von Rechnungen und Spesen, Überwachung der Lieferkette, Compliance-Prüfungen |

**Praxisbeispiel (nach dem Beispiel von Microsoft):** Eine HR-Abteilung baut zwei Agenten. Ein Konversationsagent
„Benefits-Berater“ in Teams beantwortet Fragen der Mitarbeitenden aus dem Leistungsleitfaden in SharePoint. Ein autonomer
„Anmeldungsbearbeiter“ beobachtet das HR-Postfach, liest Anmeldeformulare und aktualisiert das HR-System, ohne dass
jemand ihn startet.

**Wann ein Agent gut passt:**

- Viele Menschen stellen ähnliche Fragen, und die Antworten stehen in Dokumenten oder Systemen.
- Eine Aufgabe folgt klaren Regeln und braucht Daten aus mehreren Systemen.
- Menschen brauchen Hilfe außerhalb der Bürozeiten.

**Wann Vorsicht geboten ist:** Entscheidungen mit rechtlichen, medizinischen oder finanziellen Folgen brauchen einen
Menschen in der Schleife. Der Agent kann die Arbeit vorbereiten, und eine Person genehmigt sie.

## Wissensquellen

Mit **Wissen** (knowledge) antwortet ein Agent aus den eigenen Inhalten Ihrer Organisation statt nur aus dem allgemeinen
Training des Sprachmodells. Der Agent durchsucht die Quellen, nimmt die relevanten Passagen und formuliert eine darauf
gestützte Antwort, meist mit Quellenangaben. Das nennt man **generative Antworten** (generative answers)
(Wissensquellen).

| Wissensquelle | Was sie ist | Anmeldung für den Benutzer nötig |
|---|---|---|
| Öffentliche Websites | Websites, die Sie angeben, durchsucht mit Bing | Nein |
| Dokumente | Dateien, die Sie in den Agenten hochladen | Nein |
| SharePoint | Websites und Dokumente in SharePoint | Ja, Microsoft Entra ID |
| Dataverse | Tabellen in Dataverse | Ja, Microsoft Entra ID |
| Unternehmensdaten über Konnektoren | Daten aus anderen Systemen, von Microsoft Search indiziert, etwa aus einem Ticketsystem | Ja, Microsoft Entra ID |

Wichtige Punkte (Stand: 2026-12-20):

- **Berechtigungen werden beachtet.** Bei SharePoint-, Dataverse- und Konnektorquellen melden sich die Benutzer an, und
  der Agent nutzt nur Inhalte, die dieser Benutzer sehen darf. Zwei Mitarbeitende können auf dieselbe Frage
  unterschiedliche Antworten erhalten.
- **Grenzen hängen vom Modus ab.** Mit generativer Orchestrierung kann ein Agent zum Beispiel bis zu 25 öffentliche
  Websites und 25 SharePoint-URLs nutzen.
- **Beschreibungen steuern die Auswahl.** Bei vielen Quellen wählt der Agent die relevanten anhand ihrer Beschreibungen.

**Praxisbeispiel:** Ein IT-Helpdesk-Agent nutzt drei Quellen: die öffentliche Produktdokumentation des VPN-Herstellers
des Unternehmens, die interne IT-Wissensdatenbank in SharePoint und eine Dataverse-Tabelle bekannter Störungen. Fragt ein
Mitarbeiter „Warum kann ich mich nicht mit dem VPN verbinden?“, findet der Agent die heutige Störung in Dataverse und
antwortet mit Quellenangabe.

## Tools, einschließlich MCP-Server

Mit **Tools** kann ein Agent etwas **tun**, nicht nur antworten. Jedes Tool hat einen Namen und eine Beschreibung; mit
generativer Orchestrierung wählt der Agent ein Tool, wenn die Beschreibung zu dem passt, was der Benutzer möchte
(Tools zu Agenten hinzufügen).

| Tooltyp | Was er tut | Beispiel |
|---|---|---|
| Vorgefertigter Konnektor | Nutzt eine Aktion eines Power Platform-Konnektors | Ein Element in einer SharePoint-Liste anlegen, eine Outlook-E-Mail senden |
| Benutzerdefinierter Konnektor | Nutzt die eigene API Ihrer Organisation über einen benutzerdefinierten Konnektor | Eine Bestellung im Bestellsystem des Unternehmens prüfen |
| Agent-Flow | Führt einen Flow mit einer oder mehreren Aktionen aus | Die Genehmigung einer Führungskraft einholen, dann zwei Systeme aktualisieren |
| Prompt | Führt einen einzelnen Prompt an ein Sprachmodell aus | Ein langes Dokument in fünf Stichpunkten zusammenfassen |
| REST-API | Ruft ausgewählte Endpunkte einer API auf | Einen Lieferstatus aus der API eines Paketdienstes lesen |
| MCP-Server | Verbindet sich mit den Tools und Ressourcen, die ein MCP-Server anbietet | Über den MCP-Server eines Projektmanagementsystems Aufgaben anlegen |
| Computerverwendung (computer use) | Klickt und tippt in Websites und Desktopanwendungen, wie ein Mensch | Daten in ein altes Webportal ohne API eingeben |

Nützliche Einstellungen eines Tools: ob der Agent **vor der Ausführung den Endbenutzer fragt** (für Aktionen, die Daten
ändern), wessen **Anmeldeinformationen** es nutzt (die des Endbenutzers oder des Erstellers) und wie der Agent nach dem
Abschluss antwortet.

*Wiederholung aus Modul 3: Datenrichtlinien gelten auch hier; ein blockierter Konnektor kann nicht als Tool hinzugefügt
werden.*

### MCP-Server

Das **Model Context Protocol (MCP)** ist ein offener Standard, um KI-Agenten mit externen Systemen zu verbinden. Ein
**MCP-Server** veröffentlicht eine Liste von Tools und Ressourcen, jeweils mit Name, Beschreibung, Eingaben und Ausgaben.
Wenn Sie einen Agenten in Copilot Studio mit einem MCP-Server verbinden, erscheinen dessen Tools und Ressourcen
automatisch, und Änderungen am Server werden im Agenten sichtbar, ohne ihn neu zu bauen
(Agenten mit MCP erweitern).

Was Sie sich merken sollten (Stand: 2026-12-20):

- Copilot Studio nutzt die **Tools** und **Ressourcen**, die ein MCP-Server anbietet.
- MCP erfordert, dass die **generative Orchestrierung** eingeschaltet ist.
- Einen Server fügen Sie mit dem MCP-Onboarding-Assistenten hinzu.
- Der Ersteller ist dafür verantwortlich, einem Server, der nicht von Microsoft stammt, zu vertrauen: seine Tools prüfen,
  wissen, wer ihn betreibt, und seine Änderungen kontrollieren.

**Warum MCP wichtig ist:** Statt für jedes System einen eigenen Konnektor zu bauen, veröffentlicht ein Hersteller einen
MCP-Server, und jeder MCP-fähige Agent kann ihn nutzen. Fügt der Hersteller dem Server ein neues Tool hinzu, kann der
Agent es sofort verwenden.

**Praxisbeispiel:** Ein Softwareteam nutzt einen Issue-Tracker, der einen MCP-Server anbietet. Der Copilot Studio-Agent
des Teams verbindet sich damit und kann nun Issues suchen, neue anlegen und Kommentare hinzufügen. Fügt der Hersteller dem
Server ein Tool „Issues verknüpfen“ hinzu, erhält der Agent es automatisch.

***Prüfungsfalle***
> Wissen dient dem **Antworten** (der Agent liest Inhalte). Tools dienen dem **Handeln** (der Agent ändert etwas oder
> holt über eine Aktion aktuelle Daten). Ein MCP-Server ist ein Weg, Tools (und Ressourcen) aus einem anderen System
> hinzuzufügen, keine eigene Art von Wissensquelle.

## Themen als Gesprächspfade

Manche Gespräche müssen immer gleich ablaufen: eine Begrüßung, eine feste Datenerfassung, eine Eskalation an einen
Menschen. Dafür nutzt Copilot Studio **Themen** (topics). Ein Thema ist ein Teil eines Gesprächs, der auf einer visuellen
Arbeitsfläche aus Knoten gebaut wird: Nachrichten, Fragen, Bedingungen, Tool-Aufrufe und mehr
(Themen erstellen und bearbeiten).

- **Systemthemen** gehören zu jedem Agenten, etwa Eskalation, Neu beginnen und Gesprächsende.
- **Benutzerdefinierte Themen** sind die, die Sie selbst anlegen.
- Mit generativer Orchestrierung wählt der Agent ein Thema anhand seiner **Beschreibung**; im klassischen Modus gleicht er
  **Triggerphrasen** (trigger phrases) ab, die der Benutzer eingibt.

**Beispiel:** Ein Thema „Verlorenen Ausweis melden“ fragt nach Personalnummer, Gebäude und Uhrzeit und ruft dann ein Tool
auf, das den Ausweis sperrt. Jede Meldung erfasst dieselben Informationen in derselben Reihenfolge.

## Agenten in Kanälen veröffentlichen

Ein Agent wird von Menschen erst genutzt, wenn er **veröffentlicht** ist. Sie wählen in Copilot Studio **Veröffentlichen**
(Publish), und die aktuelle Version geht in den verbundenen Kanälen live. Nach jeder Änderung veröffentlichen Sie erneut;
die Benutzer erhalten die neue Version, wenn sie ein neues Gespräch beginnen. In Teams kann ein Benutzer „start over“
eingeben, um sie sofort zu erhalten; sonst kann es bis zu einer Stunde dauern, bis die Aktualisierung ankommt
(In Kanälen veröffentlichen).

| Kanal | Typische Zielgruppe |
|---|---|
| Microsoft Teams und Microsoft Copilot | Mitarbeitende, in den Werkzeugen, die sie täglich nutzen |
| SharePoint | Mitarbeitende auf einer Intranetseite |
| Benutzerdefinierte Website | Kunden oder Partner auf einer Unternehmenswebsite |
| Demo-Website | Tester und Stakeholder, für Feedback vor dem Livegang (nicht für die Produktion) |
| Mobile App | Benutzer der eigenen App des Unternehmens |
| WhatsApp, Facebook | Kunden über soziale Messenger |
| Weitere Kanäle über Azure Bot Service | Etwa Slack, Telegram oder E-Mail |

Die **Authentifizierung** entscheidet, wer mit dem Agenten sprechen kann und was er tun darf:

| Einstellung | Wer chatten kann | Folge |
|---|---|---|
| Mit Microsoft authentifizieren (Standard) | Angemeldete Benutzer Ihrer Organisation in Teams, Power Apps und Microsoft Copilot | Der Agent kennt den Benutzer und kann dessen Berechtigungen nutzen |
| Keine Authentifizierung | Jede Person mit dem Link | Der Agent kann keine Tools oder kein Wissen nutzen, die die Anmeldeinformationen des Benutzers brauchen |
| Manuell authentifizieren | Benutzer, die sich über einen von Ihnen konfigurierten Identitätsanbieter anmelden | Für andere Kanäle, etwa eine benutzerdefinierte Website mit Anmeldung |

**Praxisbeispiel:** Ein Reiseunternehmen veröffentlicht seinen Buchungsassistenten zuerst auf der Demo-Website, damit das
Vertriebsteam ihn ausprobiert. Nach zwei Korrekturrunden veröffentlicht es ihn auf der benutzerdefinierten Website für
Kunden ohne Authentifizierung, sodass er nur aus öffentlichen Reiseinformationen antworten kann. Ein zweiter Agent für
Mitarbeitende läuft in Teams mit Microsoft-Authentifizierung und kann Buchungen nachschlagen.

## Praktische Übungen

Optionale, empfohlene Übungen.

| Übung | Was Sie tun | Voraussetzungen laut Seite |
|---|---|---|
| Microsoft Learn: den Entwicklungsprozess eines Agenten beschreiben und einen Agenten bauen | Die offizielle Anleitung zum Bau eines IT-Support-Agenten mit Wissen und einem Tool lesen | Kostenlose Leseeinheit |
| Copilot Studio-Testversion | Einen Agenten durch Beschreiben erstellen, eine öffentliche Website als Wissen hinzufügen und ihn im Testbereich testen | Kostenlose Testversion für Einzelpersonen mit Geschäfts-, Schul- oder Unikonto; private E-Mail-Adressen werden abgelehnt; Agenten der Testversion lassen sich testen, aber nicht veröffentlichen |

> Kostenhinweis: Die Testversion endet nach ihrer Laufzeit und kann um 30 Tage verlängert werden. Verbinden Sie keine
> Unternehmenssysteme oder vertraulichen Daten mit einem Übungsagenten.

## Wichtige Konzepte zur Wiederholung

- **Agent:** KI-Assistent, der Gespräche führt, aus Wissen antwortet und mit Tools handelt; besteht aus Anweisungen,
  Wissen, Tools, Themen und Kanälen; durch Beschreiben erstellt, dann getestet und veröffentlicht.
- **Generative Orchestrierung:** Das Modell wählt Wissen, Tools und Themen zur Laufzeit anhand ihrer Beschreibungen.
- **Anwendungsfälle:** Konversationsagenten (HR, IT-Helpdesk, Kundenservice) und autonome Agenten (ausgelöst durch
  Ereignisse oder Zeitpläne: Rechnungen, Leads, Überwachung).
- **Wissensquellen:** öffentliche Websites, hochgeladene Dokumente, SharePoint, Dataverse, Unternehmensdaten über
  Konnektoren; Quellen mit Anmeldung beachten die Berechtigungen des Benutzers; generative Antworten nennen Quellen.
- **Tools:** vorgefertigte und benutzerdefinierte Konnektoren, Agent-Flows, Prompts, REST-APIs, MCP-Server,
  Computerverwendung; vor der Ausführung fragen, Anmeldeinformationen, Beschreibungen steuern die Auswahl;
  Datenrichtlinien gelten.
- **MCP:** offener Standard; ein MCP-Server veröffentlicht Tools und Ressourcen, die automatisch im Agenten erscheinen;
  erfordert generative Orchestrierung; der Ersteller prüft Server, die nicht von Microsoft stammen.
- **Wissen und Tools:** Wissen antwortet, Tools handeln.
- **Themen:** feste Gesprächspfade aus Knoten; System- und benutzerdefinierte Themen; gewählt über Beschreibung oder
  Triggerphrasen.
- **Kanäle:** Teams und Microsoft Copilot, SharePoint, benutzerdefinierte Website und Demo-Website, mobile App, WhatsApp,
  Facebook, Kanäle über Azure Bot Service; nach jeder Änderung erneut veröffentlichen.
- **Authentifizierung:** Mit Microsoft (Standard, Benutzer der Organisation), keine (jede Person, keine
  Benutzeranmeldeinformationen), manuell (andere Identitätsanbieter).

## Abgedeckte Prüfungsinhalte (Microsoft PL-900 Skills Measured)

**Domäne 5: Beschreiben Sie Funktionen und Fähigkeiten von Agenten in Microsoft Copilot Studio (20-25 %)**

- 5.1 Beschreiben, wie Agents in Copilot Studio erstellt werden
