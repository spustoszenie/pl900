# Microsoft Dataverse

*Wiederholung aus Modul 1: Dataverse ist der verwaltete Cloud-Datenspeicher, den Power Apps, Power Automate, Power BI
und Dynamics 365 gemeinsam nutzen.*

## Herkömmliche Datenbanken und Dataverse

Eine herkömmliche relationale Datenbank wie Microsoft SQL Server oder Oracle Database speichert Daten in Tabellen aus
Zeilen und Spalten. Sie ist leistungsfähig, aber alles rund um die Tabellen ist Ihre Aufgabe: Jemand entwirft das Schema,
optimiert Indizes, schreibt gespeicherte Prozeduren, richtet Benutzerberechtigungen ein und baut die
Anwendungsbildschirme und APIs. In der Praxis braucht das einen Datenbankadministrator und Entwickler.

**Dataverse** speichert Daten ebenfalls in Tabellen, ist aber eine **verwaltete Datenplattform**. Microsoft betreibt
Infrastruktur und Skalierung, und die Plattform ergänzt, was eine Geschäfts-App immer braucht: Metadaten (die
Beschreibung der Daten selbst, etwa Tabellennamen, Datentypen der Spalten und Beziehungen), Beziehungen, Geschäftslogik,
Sicherheit und fertige Integration mit Power Platform
(Was ist Dataverse?,
Learn: Unterschiede zwischen herkömmlichen Datenbanken und Dataverse).

| Bereich | Herkömmliche Datenbank | Dataverse |
|---|---|---|
| Infrastruktur | Sie installieren, patchen, sichern und skalieren den Server | Verwalteter Clouddienst |
| Schema | Von einem DBA entworfen und geändert | Ersteller legen Tabellen und Spalten im Browser an; Standardtabellen sind sofort nutzbar |
| Sicherheit | Eigene Skripte, gespeicherte Prozeduren und Datenbankberechtigungen | Integrierte rollenbasierte Sicherheit sowie Steuerung auf Zeilen- und Spaltenebene |
| Geschäftslogik | Von Entwicklern geschriebene Trigger und gespeicherte Prozeduren | Geschäftsregeln, Formelspalten und Power Fx; Code nur bei Bedarf |
| Apps erstellen | Entwickler schreiben Abfragen, APIs und Bildschirme | Power Apps, Power Automate und Copilot Studio nutzen die Daten direkt |
| Gemeinsame Bedeutung der Daten | Jedes System definiert seine eigene Struktur | Common Data Model: gemeinsame Definitionen wie Account und Contact |

Das **Common Data Model (CDM)** ist ein Standardsatz von Definitionen für gängige Geschäftsentitäten wie Konten,
Kontakte, Produkte und Fälle. Weil Dynamics 365, Power Apps und Power BI diese Definitionen teilen, lassen sich Daten aus
einem Produkt ohne Umwandlung in einem anderen nutzen.

Dataverse-Daten stehen auch der KI zur Verfügung: In Copilot Studio erstellte Agenten können Dataverse-Datensätze als
Wissen nutzen, sodass Mitarbeitende eine Frage in normaler Sprache stellen und eine Antwort auf Basis aktueller
Geschäftsdaten erhalten.

**Praxisbeispiel:** Ein Händler für Medizintechnik führt seine Serviceverträge in einer lokalen SQL Server-Datenbank.
Jeder neue Bericht und jede neue App ist ein IT-Ticket, und die Servicetechniker haben keinen mobilen Zugriff. Nach dem
Umzug der Verträge nach Dataverse baut eine Erstellerin im Serviceteam in zwei Wochen eine modellgesteuerte App für das
Büro und eine Canvas-App für die Techniker. Sicherheitsrollen beschränken jeden Techniker auf seine Region, und niemand
musste Datenbankcode schreiben.

***Prüfungsfalle***
> Dataverse ist nicht „einfach eine Datenbank in der Cloud“. Die Prüfungsantwort auf „warum Dataverse statt SQL Server
> oder einer Tabellenkalkulation“ sind die integrierten Bestandteile: Sicherheitsmodell, Geschäftslogik, Metadaten,
> Standardtabellen und die direkte Nutzung durch Power Platform, nicht reiner Speicher oder Geschwindigkeit.

## Tabellen

Eine **Tabelle** (table) enthält eine Art von Geschäftsdaten, etwa Kunden, Aufträge oder Inspektionen. Jede **Zeile**
(row) ist ein Datensatz, jede **Spalte** (column) eine Eigenschaft davon. (Ältere Dokumentation nennt sie Entitäten,
Datensätze und Felder; die aktuellen Begriffe sind Tabelle, Zeile und Spalte.)

Dataverse bringt einen Grundbestand an **Standardtabellen** für gängige Anforderungen mit, zum Beispiel Account,
Contact, Task und User. Sie können sie nutzen, anpassen oder eigene **benutzerdefinierte Tabellen** hinzufügen
(Tabellenübersicht).

| Tabellentyp | Wofür | Beispiel |
|---|---|---|
| Standard | Vorhandene Tabellen für gängige Geschäftsdaten | Account, Contact |
| Aktivität | Dinge, die zu einem Zeitpunkt passieren: mit Betreff, Beginn, Ende oder Fälligkeitsdatum | E-Mail, Telefonanruf, Termin, Aufgabe |
| Virtuell | Zeigt Daten aus einem externen System zur Laufzeit an; die Daten werden nicht in Dataverse gespeichert | Aufträge, die live aus einem ERP-System gelesen werden |
| Elastisch | Sehr große Datenmengen (zehn Millionen Zeilen und mehr) | IoT-Sensormesswerte |

Quelle: Tabellentypen
(Stand: 2026-12-20).

Beim Anlegen einer benutzerdefinierten Tabelle wählen Sie auch den **Tabellenbesitz** (ownership), der sich später nicht
mehr ändern lässt:

- **Im Besitz von Benutzer oder Team:** Jede Zeile gehört einem Benutzer oder einem Team, die Sicherheit kann also je
  Zeile unterschiedlich sein. Gut für Kundendatensätze, bei denen jede Vertriebskraft ihre Konten besitzt.
- **Im Besitz der Organisation:** Die Zeilen gehören der ganzen Organisation; der Zugriff gilt ganz oder gar nicht. Gut
  für Referenzdaten wie eine Liste von Produktkategorien.

Jede Tabelle hat eine **primäre Namensspalte** (primary column), die eine Zeile benennt (zum Beispiel den Kontonamen).
Nachschlagevorgänge auf die Tabelle zeigen diesen Wert an.

Tabellen legen Sie im Power Apps-Maker-Portal unter **Tabellen** (Tables) an: indem Sie die Tabelle Copilot beschreiben,
eine SharePoint-Liste oder eine Excel- oder CSV-Datei importieren oder mit einer leeren Tabelle beginnen
(Tabellen erstellen und bearbeiten).

## Spalten

Eine **Spalte** speichert eine Eigenschaft einer Zeile und hat einen **Datentyp**, der bestimmt, welche Werte erlaubt
sind. Der passende Typ liefert die Prüfung gleich mit: Eine Datumsspalte kann nicht „irgendwann nächsten Dienstag“
enthalten.

| Datentyp | Enthält | Beispiel |
|---|---|---|
| Text, Mehrzeiliger Text | Wörter; einzeilig oder längerer Text | Kundenname, Kommentare |
| Ganzzahl, Dezimalzahl, Gleitkommazahl | Zahlen | Menge, Gewicht |
| Währung | Geldbeträge, Währung und Wechselkurs werden für Sie verwaltet | Auftragswert |
| Nur Datum, Datum und Uhrzeit | Datum und Uhrzeit | Vertragsbeginn |
| Ja/Nein | Zwei Optionen | Ist VIP |
| Auswahl | Ein Wert aus einer festen Liste | Status: Neu, In Bearbeitung, Geschlossen |
| Optionen | Mehrere Werte aus einer festen Liste | Gesprochene Sprachen |
| Suche (Nachschlagen) | Eine Verknüpfung zu einer Zeile in einer anderen Tabelle | Der Kunde eines Auftrags |
| Datei, Bild | Dokumente und Bilder | Unterschriebener Vertrag, Produktfoto |
| E-Mail, Telefon, URL | Formatierter Text mit Prüfung | Kontaktdaten |

Quelle: Spaltendatentypen
(Stand: 2026-12-20).

Eine **Formelspalte** (formula column) berechnet ihren Wert mit einer Power Fx-Formel, statt eine Eingabe zu speichern,
zum Beispiel den vollständigen Namen aus Vor- und Nachname. Mehr dazu unten bei der Geschäftslogik.

## Beziehungen

Eine **Beziehung** (relationship) verknüpft Zeilen in zwei Tabellen, sodass ein Auftrag seinen Kunden kennt und ein Kunde
alle seine Aufträge zeigt
(Tabellenbeziehungen).

| Beziehung | Bedeutung | Wie sie entsteht | Beispiel |
|---|---|---|---|
| Eins-zu-viele (1:N) | Eine übergeordnete Zeile hat viele untergeordnete Zeilen | Eine **Nachschlagespalte** (lookup column) in der untergeordneten Tabelle | Ein Kunde hat viele Aufträge |
| Viele-zu-eins (N:1) | Dieselbe Beziehung aus Sicht der untergeordneten Tabelle | Dieselbe Nachschlagespalte | Viele Aufträge gehören zu einem Kunden |
| Viele-zu-viele (N:N) | Viele Zeilen auf beiden Seiten sind verknüpft | Eine verborgene **Beziehungstabelle** (intersect table), die Dataverse verwaltet | Studierende und Kurse: eine Person belegt viele Kurse, ein Kurs hat viele Teilnehmende |

Wenn Sie eine Nachschlagespalte hinzufügen, legt Dataverse die 1:N-Beziehung für Sie an.

Eine Beziehung hat außerdem ein **Verhalten**: was mit den untergeordneten Zeilen passiert, wenn Sie die übergeordnete
Zeile löschen, zuweisen oder freigeben.

| Verhalten | Wirkung auf untergeordnete Zeilen | Beispiel |
|---|---|---|
| Übergeordnet (Alle kaskadieren, cascade all) | Die Aktion gilt auch für die untergeordneten Zeilen; beim Löschen der übergeordneten Zeile werden sie mitgelöscht | Das Löschen eines Auftrags löscht seine Auftragspositionen |
| Referenziell, Link entfernen (remove link) | Die untergeordneten Zeilen bleiben; ihre Nachschlagespalte wird geleert | Das Löschen eines Vertriebsgebiets lässt die Kunden bestehen, ohne Gebiet |
| Referenziell, Einschränken (restrict) | Die übergeordnete Zeile kann nicht gelöscht werden, solange untergeordnete Zeilen existieren | Ein Produkt kann nicht gelöscht werden, solange Aufträge es verwenden |

***Prüfungsfalle***
> 1:N und N:1 sind eine Beziehung aus zwei Blickwinkeln, entstanden durch eine Nachschlagespalte. N:N ist der einzige Typ,
> der eine zusätzliche Tabelle (Beziehungstabelle) braucht, und Dataverse legt sie für Sie an.

## Formulare und Ansichten

Modellgesteuerte Apps (später ausführlich) zeigen Dataverse-Daten über **Formulare** (forms) und **Ansichten** (views),
die Sie an der Tabelle definieren. Sie gehören zur Tabelle, sodass jede App, die die Tabelle nutzt, sie wiederverwenden
kann.

Eine **Ansicht** ist eine Liste von Zeilen: welche Spalten angezeigt werden, wie gefiltert und wie sortiert wird, zum
Beispiel „Aktive Konten in Deutschland, nach Name sortiert“
(Ansichten erstellen und bearbeiten).

| Ansichtstyp | Wer sie sieht | Zweck |
|---|---|---|
| Öffentlich | Alle Benutzer der App, in der Ansichtsauswahl | Gemeinsame Listen wie „Offene Fälle nach Priorität“ |
| Persönlich | Die Person, die sie erstellt hat, sofern nicht freigegeben | Eine eigene gefilterte Liste |
| System | Wird von der App selbst genutzt, nicht in der Ansichtsauswahl | Schnellsuche (welche Spalten die Suche verwendet), Erweiterte Suche, Zugeordnet (verknüpfte Zeilen), Suche (die Liste beim Auswählen eines Nachschlagewerts) |

Ein **Formular** zeigt und bearbeitet eine Zeile
(Formulartypen):

| Formulartyp | Zweck | Beispiel |
|---|---|---|
| Hauptformular | Das vollständige Formular zum Anzeigen und Bearbeiten einer Zeile | Der komplette Kundendatensatz mit Registerkarten und Abschnitten |
| Schnellerfassung | Ein kurzes Formular zum schnellen Hinzufügen einer Zeile, ohne den aktuellen Bildschirm zu verlassen | Einen Kontakt hinzufügen, während man an einem Konto arbeitet |
| Schnellansicht | Ein schreibgeschützter Block in einem anderen Formular, der Daten aus einer verknüpften Zeile zeigt | Die Telefonnummer des Kunden auf einem Auftragsformular anzeigen |
| Kartenformular | Ein kompaktes Formular für Listen, vor allem auf Mobilgeräten | Eine kleine Kachel pro Fall in einer Liste |

**Praxisbeispiel:** Ein Supportteam arbeitet mit der öffentlichen Ansicht „Offene Fälle nach Priorität“. Eine
Mitarbeiterin öffnet einen Fall im Hauptformular, sieht die Vertragsstufe des Kunden über eine Schnellansicht und legt
über die Schnellerfassung einen neuen Kontakt an, ohne den Fall zu verlassen.

## Geschäftslogik in Dataverse

Geschäftslogik hält Daten korrekt und Prozesse einheitlich. In Dataverse definieren Sie sie einmal an der Tabelle, und
sie gilt überall, wo die Daten verwendet werden. Microsoft empfiehlt zuerst die No-Code- und Low-Code-Optionen und eigenen
Code nur, wenn diese nicht ausreichen
(Plug-Ins).

| Option | Was sie tut | Erforderliche Kenntnisse | Beispiel |
|---|---|---|---|
| Geschäftsregel | Wenn eine Bedingung erfüllt ist: Wert setzen oder leeren, Standardwert setzen, Fehler anzeigen; in Formularen zusätzlich eine Spalte erforderlich machen, ausblenden oder sperren | Kein Code, visueller Designer | Ist der Rabatt höher als 20 %, einen Fehler anzeigen, sofern keine Führungskraft zugestimmt hat |
| Formelspalte | Berechnet einen Wert mit einer Power Fx-Formel | Low-Code (Power Fx) | Gesamtpreis = Menge mal Einzelpreis |
| Geschäftsprozessflow | Führt Benutzer durch feste Phasen und Schritte in einem Formular | Kein Code | Vom Lead zur Verkaufschance: qualifizieren, entwickeln, anbieten, abschließen |
| Power Automate-Cloud-Flow | Führt einen Prozess aus, wenn sich Daten ändern | Low-Code | Wenn ein Fall geschlossen wird, eine Zufriedenheitsumfrage per E-Mail senden |
| Low-Code-Plug-In (Vorschau) | Power Fx-Logik, die auf dem Server läuft, wenn eine Zeile erstellt, aktualisiert oder gelöscht wird | Low-Code (Power Fx) | Eine Buchung ablehnen, deren Enddatum vor dem Startdatum liegt |
| Plug-In | Eigener .NET-Code, der bei Dataverse-Ereignissen ausgeführt wird | Professionelle Entwicklung | Vor dem Speichern eines Auftrags ein Kreditlimit in einem externen System prüfen |

Details aus Microsoft Learn (Stand: 2026-12-20):

- **Geschäftsregeln** (Geschäftsregel erstellen)
  haben einen Bereich (scope). Mit dem Bereich **Entität** (Entity, also die Tabelle) läuft die Regel in
  modellgesteuerten Formularen und auf dem Server; mit **Alle Formulare** (All Forms) oder einem bestimmten Formular
  läuft sie nur in Formularen. Canvas-Apps brauchen den Tabellenbereich und erhalten nur die Aktionen, die nicht von einem
  Formular abhängen.
- **Formelspalten** (Formelspalten)
  werden in Power Fx geschrieben; sie können keine Währung ausgeben, und eine Formel ist auf 1.000 Zeichen begrenzt.
- **Low-Code-Plug-Ins** (Low-Code-Plug-Ins)
  sind ein Vorschaufeature.

### Power Fx

**Power Fx** ist die Low-Code-Formelsprache von Power Platform
(Power Fx-Übersicht). Sie ist an Excel-Formeln
angelehnt: Sie schreiben einen Ausdruck, und sein Wert wird automatisch neu berechnet, wenn sich die Eingaben ändern, wie
eine Zelle in einem Arbeitsblatt. Dieselbe Sprache wird in Canvas-Apps, Formelspalten, Low-Code-Plug-Ins und an weiteren
Stellen der Plattform verwendet.

Eine Formelspalte für eine Auftragsposition könnte so aussehen:

```
Quantity * 'Unit Price'
```

**Praxisbeispiel:** Ein Analyst im Vertriebsinnendienst kennt Excel sehr gut, hat aber nie programmiert. Weil Power Fx
wie Excel aussieht, schreibt er die Formelspalte für Auftragssummen und eine Geschäftsregel für Rabattgrenzen ohne Hilfe
der IT.

***Prüfungsfalle***
> Wenn eine Frage nach dem einfachsten Weg fragt, eine Regel für Daten ohne Code durchzusetzen, ist die Antwort meist eine
> Geschäftsregel (oder eine Formelspalte für berechnete Werte). Plug-Ins sind für professionelle Entwickler und für
> komplexe oder externe Logik gedacht.

## KI zum Erstellen und Bearbeiten von Tabellen nutzen

Mit Copilot in Power Apps entwerfen Sie Dataverse-Tabellen, indem Sie sie in Alltagssprache beschreiben
(Learn: Tabellen, Spalten und Beziehungen im Gespräch erstellen und bearbeiten,
FAQ: Apps und Tabellen im Gespräch erstellen).

So funktioniert es:

1. Öffnen Sie im Maker-Portal **Tabellen** (Tables) und wählen Sie **Mit Copilot beginnen** (Start with Copilot).
2. Beschreiben Sie die Daten, zum Beispiel: „Eine Tabelle für Mitarbeiterschulungen: Kursname, Mitarbeiter,
   Abschlussdatum und Punktzahl.“
3. Copilot schlägt die Tabelle mit Spaltennamen, Datentypen und Beispielzeilen vor, damit Sie prüfen können, ob die
   Struktur sinnvoll ist. Die Beispieldaten sind erfunden.
4. Verfeinern Sie sie mit weiteren Prompts: „Mach die Spalte Anbieter erforderlich“, „Ändere die Punktzahl in eine
   Ganzzahl“, „Füge eine Auswahlspalte Kategorie mit Compliance, Technik und Sicherheit hinzu“.
5. Beschreiben Sie Beziehungen in einfachen Worten, zum Beispiel „jeder Schulungsdatensatz gehört zu einem
   Mitarbeiter“, und Copilot schlägt eine Nachschlagespalte zur Tabelle Mitarbeiter vor (eine 1:N-Beziehung).
6. Prüfen und speichern Sie. Die Tabelle steht danach Apps, Flows und Agenten in der Umgebung zur Verfügung.

Von Microsoft genannte Voraussetzungen: eine Dataverse-Datenbank in der Umgebung und eine unterstützte Browsersprache;
das Feature kann Nutzungsgrenzen haben und ist möglicherweise nicht in jeder Region verfügbar.

**Praxisbeispiel:** Eine HR-Koordinatorin muss Sicherheitszertifikate erfassen. Statt den Tabellendesigner zu lernen,
beschreibt sie die Daten Copilot, prüft die vorgeschlagenen Spalten, ändert einen Datentyp und verknüpft die Tabelle mit
einem weiteren Prompt mit der vorhandenen Tabelle Mitarbeiter.

Prüfen Sie immer, was Copilot vorschlägt: Datentypen und Beziehungen lassen sich nur schwer ändern, sobald echte Daten
vorhanden sind.

## Praktische Übungen

Optionale, empfohlene Übungen.

| Übung | Was Sie tun | Voraussetzungen laut Seite |
|---|---|---|
| Microsoft Learn: Microsoft Dataverse beschreiben | Das offizielle Modul lesen (Datenbanken und Dataverse, Tabellen, Geschäftslogik, Formulare und Ansichten, Copilot, Power Fx) und die Bewertung bearbeiten | Kostenlos; Leseeinheiten mit einer Modulbewertung |
| Eine Tabelle erstellen im Maker-Portal | Eine benutzerdefinierte Tabelle mit einigen Spalten anlegen und dann „Mit Copilot beginnen“ ausprobieren | Eine Dataverse-Umgebung und die Rolle System Customizer oder höher |

> Kostenhinweis: Eine Dataverse-Umgebung gibt es mit einer Testversion oder einer kostenpflichtigen Lizenz. Nutzen Sie
> für Übungen eine Testumgebung, keine Produktionsumgebung Ihres Unternehmens.

## Wichtige Konzepte zur Wiederholung

- **Dataverse und herkömmliche Datenbank:** Beide nutzen Tabellen, aber Dataverse ist verwaltet und ergänzt Metadaten,
  Sicherheitsrollen, Geschäftslogik, Standardtabellen und die direkte Nutzung durch Power Platform; für die Grundlagen
  sind weder DBA noch eigener Code nötig.
- **Common Data Model:** gemeinsame Definitionen (Account, Contact, Product, Case), damit Daten in Dynamics 365, Power
  Apps und Power BI zusammenpassen.
- **Tabellentypen:** Standard, Aktivität (zeitbezogen, etwa E-Mail oder Aufgabe), virtuell (externe Daten zur Laufzeit),
  elastisch (sehr große Mengen).
- **Tabellenbesitz:** im Besitz von Benutzer oder Team (Sicherheit je Zeile) oder im Besitz der Organisation
  (Referenzdaten); beim Anlegen festgelegt.
- **Primäre Namensspalte:** benennt jede Zeile; wird in Nachschlagevorgängen angezeigt.
- **Spaltendatentypen:** bestimmen gültige Werte; Suche (Nachschlagen) verknüpft Tabellen; Auswahl ist ein Wert,
  Optionen sind mehrere.
- **Beziehungen:** 1:N (Nachschlagespalte, N:1 ist dieselbe aus Sicht der untergeordneten Tabelle) und N:N
  (Beziehungstabelle). Verhalten: übergeordnet gibt Aktionen an untergeordnete Zeilen weiter; referenziell lässt sie
  bestehen oder verhindert das Löschen.
- **Ansichten:** öffentlich, persönlich, System (Schnellsuche, Erweiterte Suche, Zugeordnet, Suche).
- **Formulare:** Hauptformular, Schnellerfassung, Schnellansicht, Kartenformular.
- **Geschäftslogik:** Geschäftsregeln (kein Code), Formelspalten und Low-Code-Plug-Ins (Power Fx),
  Geschäftsprozessflows, Cloud-Flows, Plug-Ins (.NET-Code, letztes Mittel).
- **Power Fx:** an Excel angelehnte Low-Code-Formelsprache der gesamten Power Platform.
- **KI für Tabellen:** die Tabelle Copilot beschreiben, vorgeschlagene Spalten, Datentypen, Beispieldaten und
  Beziehungen prüfen, per Prompt verfeinern und dann speichern.

## Abgedeckte Prüfungsinhalte (Microsoft PL-900 Skills Measured)

**Domäne 2: Microsoft Power Platform-Umgebung verwalten (20-25 %)**

- 2.1 Beschreiben von Microsoft Dataverse
