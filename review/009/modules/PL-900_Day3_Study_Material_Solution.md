# Verwaltung, Sicherheit und Governance

Wenn jede Person im Unternehmen eine App oder einen Flow bauen kann, muss jemand sicherstellen, dass Testarbeit die
Produktion nicht beschädigt, dass Menschen nur die Daten sehen, die sie sehen sollen, und dass ein Flow nicht unbemerkt
Kundendaten in eine private Dropbox kopiert. Das ist **Governance**. Power Platform regelt sie mit Umgebungen, einem
mehrschichtigen Sicherheitsmodell, Datenrichtlinien, Überwachung und kontrollierten Bereitstellungen.

## Umgebungen

Eine **Umgebung** (environment) ist ein Container für die Apps, Flows, Agenten, Verbindungen und Geschäftsdaten einer
Organisation. Sie ist zugleich eine **Sicherheits- und Trenngrenze**: Für unterschiedliche Zwecke, Teams oder
Zielgruppen verwenden Sie unterschiedliche Umgebungen
(Umgebungsübersicht).

Wichtige Fakten zu jeder Umgebung:

- Sie gehört zu genau einem Microsoft Entra-Mandanten; nur Benutzer dieses Mandanten können ihre Ressourcen nutzen.
- Sie wird in einer **geografischen Region** erstellt, und ihre Daten bleiben in dieser Region.
- Sie hat **keine oder eine Dataverse-Datenbank**.
- Apps und Flows verbinden sich mit Daten in **ihrer eigenen Umgebung**. Eine App in Test liest nicht die Datenbank in
  Dev.

| Umgebungstyp | Zweck | Wichtige Fakten |
|---|---|---|
| Standardumgebung | Automatisch erstellt, eine pro Mandant | Jeder lizenzierte Benutzer kann hier bauen; gedacht für Experimente und Testentwicklung, nicht für produktive Workloads; kann nicht gelöscht werden |
| Produktionsumgebung | Dauerhafte Geschäftslösungen | Empfohlen für alles, worauf sich das Unternehmen verlässt |
| Sandbox-Umgebung | Entwicklung und Test | Keine Produktion; kann kopiert und zurückgesetzt werden |
| Testumgebung (Trial) | Kurzfristige Erprobung | Läuft nach 30 Tagen ab; eine pro Benutzer |
| Entwicklerumgebung | Eine persönliche Umgebung für einen Ersteller | Läuft als verwaltete Umgebung; eine pro Benutzer; nur der Besitzer nutzt sie |

Quelle: Umgebungsübersicht (Stand: 2026-12-20).

**Praxisbeispiel:** Das Operations-Team einer Bank baut einen Tracker für Kreditunterlagen. Die Erstellerin entwickelt
ihn in einer Entwicklerumgebung, das Team testet ihn in einer Sandbox mit Testdaten, und die fertige App läuft in einer
Produktionsumgebung, die nur die Operations-Abteilung nutzen kann. Eine Fehlerkorrektur in der Entwicklung berührt die
Live-App erst, wenn sie getestet und bereitgestellt ist.

Rollen auf Umgebungsebene legen fest, wer eine Umgebung verwalten und darin bauen darf:

| Rolle | Darf |
|---|---|
| Umgebungsadministrator (Environment Admin) | Alle Verwaltungsaufgaben in einer Umgebung **ohne** Dataverse-Datenbank: Mitglieder verwalten, eine Dataverse-Datenbank hinzufügen, Datenrichtlinien festlegen |
| Umgebungsersteller (Environment Maker) | Apps, Flows, Verbindungen und benutzerdefinierte Konnektoren erstellen; kein automatischer Zugriff auf die Daten |

Sobald eine Umgebung eine Dataverse-Datenbank hat, erfordert die vollständige Verwaltung die Dataverse-Sicherheitsrolle
**Systemadministrator** (System Administrator), siehe unten
(Dataverse-Sicherheitsrollen).

***Prüfungsfalle***
> Die Standardumgebung teilen sich alle lizenzierten Benutzer des Mandanten. Für Experimente ist sie in Ordnung, aber
> geschäftskritische Lösungen gehören in eine eigene Produktionsumgebung mit kontrolliertem Zugriff.

## Das Sicherheitsmodell von Power Platform

Sicherheit in Power Platform funktioniert in **Schichten**. Ein Benutzer muss jede davon passieren, um an Daten zu
gelangen
(Sicherheit in Dataverse).

| Schicht | Welche Frage sie beantwortet | Wie sie funktioniert |
|---|---|---|
| Authentifizierung | Wer sind Sie? | Microsoft Entra ID meldet den Benutzer an |
| Lizenzierung | Dürfen Sie das Produkt überhaupt nutzen? | Die Lizenz ist die erste Hürde für Power Apps, Power Automate und andere Komponenten |
| Umgebung | Welchen Arbeitsbereich dürfen Sie betreten? | Umgebungen trennen Apps und Daten; jede kann eigene Sicherheit haben |
| Sicherheitsrollen | Was dürfen Sie mit welchen Tabellen tun? | Dataverse-Sicherheitsrollen gewähren Berechtigungen je Tabelle |
| Unternehmenseinheiten und Teams | Wessen Daten erreichen Sie? | Daten werden nach Organisationseinheit gruppiert; Teams teilen Zugriff |
| Zeilen- und Spaltensicherheit | Welche Zeilen und Felder genau? | Besitz, Freigabe, Hierarchie und Sicherheit auf Spaltenebene |

### Sicherheitsrollen

Eine **Sicherheitsrolle** (security role) ist ein Satz von **Berechtigungen** (privileges) auf Tabellen, jeweils mit einer
**Zugriffsebene** (access level)
(Sicherheitsrollen und Berechtigungen).

- **Berechtigungen:** Erstellen, Lesen, Schreiben, Löschen, Anfügen, Anfügen an, Zuweisen und Teilen. Anfügen (Append)
  verknüpft die aktuelle Zeile mit einer anderen Zeile (eine Notiz mit einem Konto); Anfügen an (Append To) erlaubt, dass
  andere Zeilen mit dieser Zeile verknüpft werden; Zuweisen (Assign) übergibt den Besitz einer Zeile an jemand anderen;
  Teilen (Share) gibt einem anderen Benutzer Zugriff, während Sie Ihren behalten.
- **Zugriffsebenen**, von der engsten zur weitesten: Nichts (kein Zugriff), Benutzer (Zeilen, die der Benutzer besitzt
  oder die für ihn, sein Team oder die Organisation freigegeben sind), Unternehmenseinheit, Übergeordnet: Untergeordneter
  Konzernmandant (Parent: Child Business Units, also die eigene und alle untergeordneten Unternehmenseinheiten),
  Organisation (alle Zeilen).
- Ein Benutzer kann mehrere Rollen haben. Die Berechtigungen **addieren sich**: Der Benutzer erhält den weitesten Zugriff
  aller seiner Rollen.

Einige vordefinierte Rollen in einer Umgebung mit Dataverse
(Dataverse-Sicherheitsrollen):

| Rolle | Typische Inhaber | Darf |
|---|---|---|
| Systemadministrator | IT-Administrator der Umgebung | Vollzugriff, einschließlich aller Daten und Einstellungen |
| System Customizer | Ersteller, der Tabellen entwirft | Die Umgebung anpassen, etwa Tabellen und Spalten anlegen |
| Umgebungsersteller | Ersteller | Apps, Flows und Verbindungen bauen, ohne Datenzugriff |
| Einfacher Benutzer (Basic User) | Endbenutzer | Grundzugriff für Personen, die Apps nutzen; ein häufiger Ausgangspunkt für eigene Rollen |

Administratoren des gesamten Mandanten, etwa ein Power Platform-Administrator, erhalten ihre Rolle im Microsoft 365 Admin
Center. Sie verwalten Umgebungen, sehen aber Dataverse-Daten **nicht** automatisch; dafür brauchen sie die Rolle
Systemadministrator in der Umgebung.

### Unternehmenseinheiten und Teams

Eine **Unternehmenseinheit** (business unit) gruppiert Benutzer und Daten nach Abteilung oder Bereich, etwa Vertrieb
Deutschland oder Service Polen. Unternehmenseinheiten bilden eine Hierarchie unter einer **Stammunternehmenseinheit**.
Jeder Benutzer gehört genau einer Unternehmenseinheit an. Die Mitgliedschaft allein öffnet die Daten nicht: Die
Zugriffsebene in der Sicherheitsrolle des Benutzers entscheidet, ob er nur seine eigenen Zeilen oder alle Zeilen seiner
Unternehmenseinheit sieht
(Unternehmenseinheiten,
besitzbasierte Sicherheit).

Ein **Team** gibt einer Gruppe von Benutzern gemeinsamen Zugriff
(Teams in Dataverse):

| Teamtyp | Besitzt Zeilen und hat Rollen | Mitgliedschaft | Verwendet für |
|---|---|---|---|
| Besitzerteam | Ja | Manuell hinzugefügt | Ein Team, das gemeinsam Datensätze besitzt, etwa ein regionales Vertriebsteam |
| Zugriffsteam | Nein | Manuell oder pro Datensatz hinzugefügt | Einen einzelnen Datensatz für eine Gruppe freigeben, etwa für ein Deal-Team bei einer großen Verkaufschance |
| Microsoft Entra-Gruppenteam | Ja | Aus einer Microsoft Entra-Sicherheitsgruppe oder Microsoft 365-Gruppe übernommen | Gruppen nutzen, die die IT bereits verwaltet |

### Zugriff auf Zeilen und Spalten

Bei einer einzelnen Zeile prüft Dataverse die Berechtigungen des Benutzers und dann, ob er die Zeile besitzt,
Rollenzugriff darauf hat, sie über eine **Freigabe** erhalten hat oder sie über die Vorgesetzten-**Hierarchie** erreicht
(Wie der Zugriff auf einen Datensatz bestimmt wird).

Die **Sicherheit auf Spaltenebene** (column-level security) schützt einzelne Spalten, etwa ein Gehalt oder eine
Ausweisnummer. Ein **Spaltensicherheitsprofil** (column security profile) legt fest, welche Benutzer oder Teams die
Spalte lesen, unmaskiert lesen, aktualisieren oder erstellen dürfen (in der Oberfläche: Lesen, Demaskierte lesen, Update,
Erstellen). Werte können ganz ausgeblendet oder maskiert werden. Für Systemadministratoren gilt diese Einschränkung nie
(Sicherheit auf Spaltenebene).

**Apps freigeben:** Eine Canvas-App wird direkt für Benutzer oder Microsoft Entra-Gruppen freigegeben; eine
modellgesteuerte App über Sicherheitsrollen. In beiden Fällen sieht der Benutzer nur die Daten, die die
Dataverse-Sicherheit zulässt.

**Praxisbeispiel:** Eine HR-App speichert Mitarbeiterdatensätze. Führungskräfte im Vertrieb Deutschland sehen nur die
Mitarbeitenden ihrer Unternehmenseinheit (Zugriffsebene Unternehmenseinheit). Die Gehaltsspalte ist auf Spaltenebene
geschützt, sodass nur das HR-Vergütungsteam sie über ein Spaltensicherheitsprofil lesen kann. Alle anderen sehen die
Mitarbeiterzeile ohne Gehalt.

***Prüfungsfalle***
> Wer eine App freigibt, gibt nicht ihre Daten frei. Ein Benutzer, der die App erhält, aber keine Sicherheitsrolle mit
> Lesezugriff auf die Tabelle hat, sieht eine leere App oder einen Fehler. App-Zugriff und Datenzugriff sind getrennt.

## Datenrichtlinien

**Datenrichtlinien** (data policies, früher Richtlinien zur Verhinderung von Datenverlust oder DLP-Richtlinien genannt)
sind Leitplanken, die steuern, **welche Konnektoren** Ersteller zusammen verwenden dürfen
(Datenrichtlinien,
Datenrichtlinien verwalten).

Ein Administrator ordnet Konnektoren drei Gruppen zu:

| Gruppe | Bedeutung | Beispielzuordnung |
|---|---|---|
| Geschäftlich (Business) | Konnektoren, die für Geschäftsdaten erlaubt sind | SharePoint, Office 365 Outlook, Dataverse |
| Nicht geschäftlich (Non-business) | Erlaubte Konnektoren, aber für nicht vertrauliche Daten; neue Konnektoren landen standardmäßig hier | Wetter, Nachrichtenfeeds |
| Blockiert (Blocked) | Konnektoren, die nicht verwendet werden dürfen | Ein privater Filesharing-Dienst |

Die Regel: Eine App oder ein Flow darf einen Konnektor der Gruppe „Geschäftlich“ **nicht mit** einem Konnektor der Gruppe
„Nicht geschäftlich“ **kombinieren**, sodass Geschäftsdaten nicht in einen Dienst außerhalb der geschäftlichen Gruppe
fließen. Manche Konnektoren, etwa SharePoint, lassen sich nicht blockieren.

Geltungsbereich: Eine Richtlinie **auf Mandantenebene** erstellt ein Power Platform-Administrator; sie kann alle oder
ausgewählte Umgebungen abdecken. Eine Richtlinie **auf Umgebungsebene** erstellt ein Umgebungsadministrator (in einer Umgebung
mit Dataverse ein Systemadministrator), und sie kann Mandantenrichtlinien nicht außer Kraft setzen.

Was ein Ersteller sieht: Ein Flow, der gegen eine Richtlinie verstößt, lässt sich nicht speichern und meldet, dass er
durch eine Richtlinie blockiert ist. Bestehende Apps und Flows, die gegen eine neue Richtlinie verstoßen, werden
angehalten.

**Praxisbeispiel:** Ein Mitarbeiter im Marketing baut einen Flow, der neue SharePoint-Leads in ein privates Gmail-Konto
kopiert. SharePoint ist in der Gruppe „Geschäftlich“, Gmail in „Nicht geschäftlich“, daher wird der Flow beim Speichern
blockiert. Kundendaten bleiben in genehmigten Diensten, ohne dass jemand jeden Flow von Hand prüfen muss.

## Datenschutz und Barrierefreiheit

### Datenschutz

Datenschutzgesetze wie die DSGVO (GDPR) geben Menschen Rechte an ihren personenbezogenen Daten. Organisationen müssen
auf eine **Anfrage betroffener Personen** (data subject request, DSR) reagieren können: die Daten einer Person finden und
sie dann zeigen, berichtigen, exportieren, einschränken oder löschen. Microsoft beschreibt, wie das für Power Apps, Power
Automate, Copilot Studio und Dataverse mit den Verwaltungswerkzeugen geht
(Antworten auf Anfragen betroffener Personen).

| DSR-Aktion | Was der Administrator in Power Platform tut |
|---|---|
| Ermitteln | Apps, Flows, Verbindungen, Umgebungen und Dataverse-Zeilen der Person finden, mit Admin-Portalen und PowerShell |
| Zugreifen und exportieren | Die personenbezogenen Daten in einem maschinenlesbaren Format bereitstellen |
| Berichtigen | Die Daten korrigieren, soweit der Dienst es erlaubt; Identitätsdaten werden in Microsoft Entra ID berichtigt |
| Einschränken | Lizenzen entfernen oder den Zugriff abschalten, die Daten aber behalten |
| Löschen | Die personenbezogenen Daten entfernen; Ressourcen eines ausgeschiedenen Benutzers werden geprüft und neu zugewiesen oder gelöscht |

Microsoft veröffentlicht seine Informationen zu Datenschutz und Compliance im **Microsoft Trust Center** sowie
Prüfberichte und Compliance-Dokumente im **Service Trust Portal**; Organisationen prüfen dort, wie Microsoft mit ihren
Daten umgeht.

Datenschutz entsteht auch durch das Sicherheitsmodell selbst: Umgebungen in einer gewählten Region, Sicherheitsrollen,
Sicherheit auf Spaltenebene und Datenrichtlinien begrenzen, wer personenbezogene Daten sehen und bewegen kann.

**Praxisbeispiel:** Ein ehemaliger Kunde eines Onlinehändlers fordert alle Daten an, die das Unternehmen über ihn
speichert. Der Administrator durchsucht die Dataverse-Kundentabellen sowie die Apps und Flows für Bestellungen, exportiert
die Datensätze für den Kunden und löscht sie nach der rechtlichen Prüfung.

### Barrierefreiheit

Apps müssen für Menschen mit Behinderungen nutzbar sein, zum Beispiel für Personen, die einen Bildschirmleser oder nur
eine Tastatur verwenden. Der übliche Maßstab sind die Web Content Accessibility Guidelines (WCAG), die das PL-900-Training
von Microsoft mit der Stufe
WCAG 2.2 AA nennt
(Learn: Datenschutz- und Barrierefreiheitsrichtlinien).
Power Apps unterstützt das, und der Ersteller ist dafür verantwortlich, es zu nutzen
(Barrierefreie Canvas-Apps):

| Anforderung | Was der Ersteller tut |
|---|---|
| Probleme finden | Die **Barrierefreiheitsprüfung** (Accessibility checker) in Power Apps Studio ausführen |
| Bildschirmleser | Die Eigenschaft **AccessibleLabel** bei Eingaben und aussagekräftigen Bildern setzen; bei dekorativen Bildern leer lassen |
| Nur Tastatur | Jedes interaktive Steuerelement mit der Tastatur erreichbar machen (Eigenschaft AcceptsFocus; TabIndex 0 bei klassischen Steuerelementen), in einer logischen Reihenfolge |
| Sehbehinderung | Ein Textkontrastverhältnis von mindestens 4.5:1 einhalten und Zoom mit reaktionsfähigen Layouts unterstützen |
| Struktur | Jedem Bildschirm eine Überschrift geben, für anklickbaren Text Schaltflächen verwenden |
| Video | Untertitel und Transkripte hinzufügen |

Microsoft nennt Bildschirmleser, die mit Power Apps geprüft wurden, darunter Narrator, JAWS, NVDA, TalkBack und
VoiceOver.

**Praxisbeispiel:** Eine Behörde veröffentlicht eine interne App für Urlaubsanträge. Die Barrierefreiheitsprüfung meldet
Bildschaltflächen ohne Beschriftung. Die Erstellerin ergänzt AccessibleLabel-Text („Antrag senden“), und ein Kollege, der
einen Bildschirmleser nutzt, kann die App jetzt verwenden.

## Überwachung und Analyse

Administratoren und Ersteller müssen wissen, was genutzt wird, was fehlschlägt und was riskant ist. Das **Power Platform
admin center** bietet mehrere Ansichten:

| Werkzeug | Was es zeigt | Wer es nutzt |
|---|---|---|
| Monitor | Betriebszustand von Apps (Canvas, modellgesteuert, Code), Cloud- und Desktop-Flows und Copilot Studio-Agenten, mit Warnungen und Empfehlungen | Ersteller verbessern ihre Ressourcen; Administratoren beobachten den Zustand von Mandant oder Umgebung |
| Dataverse-Analyse | Aktive Benutzer, API-Aufrufe, Ergebnisse von Plug-Ins und Workflows, je Umgebung | Umgebungsadministratoren und Power Platform-Administratoren |
| Sicherheitsübersicht | Eine Sicherheitsbewertung (Vorschau) mit Empfehlungen, etwa Überwachung einschalten oder Freigaben begrenzen | Mandantenadministratoren |
| Nutzungseinblicke der verwalteten Umgebungen | Wöchentliche Zusammenfassungen dessen, was Ersteller bauen und nutzen | Administratoren |

Fakten aus Microsoft Learn (Stand: 2026-12-20):

- **Monitor**-Metriken stammen aus täglich zusammengefassten Protokollen, nicht in Echtzeit; Metriken werden 28 Tage
  aufbewahrt
  (Überwachungsübersicht).
- **Dataverse-Analyse**-Dashboards zeigen meist die letzten 30 Tage und lassen sich nach Excel herunterladen
  (Dataverse-Analyse).
- Die **Sicherheitsbewertung** (security score, Vorschau) ist Niedrig, Mittel oder Hoch, wird etwa einmal täglich
  aktualisiert und erfordert, dass die mandantenweite Analyse eingeschaltet ist
  (Sicherheitsübersicht).

**Verwaltete Umgebungen** (Managed Environments) sind ein Premium-Paket von Governance-Features, das ein Administrator für
eine Umgebung einschaltet, zum Beispiel Freigabegrenzen, wöchentliche Nutzungseinblicke, eine Ansicht aller
Datenrichtlinien, die für die Umgebung gelten, Pipelines, die Lösungsprüfung und eine IP-Firewall. Sie sind enthalten
in eigenständigen Lizenzen für Power Apps, Power Automate, Copilot Studio, Power Pages und Dynamics 365
(Verwaltete Umgebungen).

**Praxisbeispiel:** Ein Center-of-Excellence-Team sieht im Monitor, dass ein viel genutzter Spesenflow bei 15 % seiner
Ausführungen fehlschlägt. Die Empfehlung verweist auf eine Zeitüberschreitung in einer Aktion. Die Erstellerin behebt
sie, und in der folgenden Woche liegt die Fehlerquote nahe null.

## Anwendungslebenszyklusverwaltung mit Pipelines

Die **Anwendungslebenszyklusverwaltung** (application lifecycle management, ALM) ist der Prozess, eine Lösung
kontrolliert und wiederholbar von der Entwicklung über den Test in die Produktion zu bringen. In Power Platform ist die
Einheit, die Sie bewegen, eine **Lösung** (solution).

Eine **Lösung** ist ein Paket aus Komponenten: Tabellen, Spalten, Formulare, Ansichten, Geschäftsregeln, Apps, Flows und
mehr
(Lösungskonzepte).

| Lösungstyp | Wo verwendet | Bearbeitbar |
|---|---|---|
| Nicht verwaltet | Entwicklungsumgebung; die Arbeitsquelle | Ja |
| Verwaltet | Test und Produktion; ein fertiges, gesperrtes Paket | Nein; Sie ändern die nicht verwaltete Quelle und stellen erneut bereit |

**Pipelines in Power Platform** lassen Ersteller und Administratoren Lösungen über festgelegte Phasen bereitstellen, zum
Beispiel Entwicklung, dann Test, dann Produktion, direkt im Produkt
(Pipelines-Übersicht):

- Ein Administrator richtet die Pipeline in einer **Hostumgebung** (Pipeline-Host) ein und legt die Phasen und
  Zielumgebungen fest.
- Ein Ersteller startet eine Bereitstellung mit wenigen Klicks aus der Entwicklungsumgebung.
- Die Pipeline exportiert die Lösung einmal und bewegt **dasselbe verwaltete Artefakt** der Reihe nach durch die Phasen,
  sodass niemand es unterwegs ändern kann.
- Administratoren können vor einer Phase **Genehmigungen** verlangen, mit **delegierten Bereitstellungen** (delegated
  deployments), bei denen ein Dienstprinzipal oder ein festgelegter Benutzer die Bereitstellung besitzt.
- Zielumgebungen wie Test und Produktion müssen **verwaltete Umgebungen** sein; Entwicklerumgebungen und der Host müssen
  es nicht.
- Frühere Versionen lassen sich erneut bereitstellen, wenn die Rollback-Einstellung eingeschaltet ist.
- Pipelines stellen Lösungskomponenten und Konfiguration (Verbindungen, Umgebungsvariablen) bereit, nicht die
  Tabellendaten.

**Praxisbeispiel:** Der Kredit-Tracker der Bank von oben erhält eine neue Spalte. Die Erstellerin fügt sie in der nicht
verwalteten Lösung der Entwicklungsumgebung hinzu und startet die Pipeline. Diese stellt in der Testumgebung bereit; nach
dem Test durch die Fachabteilung genehmigt eine Führungskraft die Produktionsphase, und die Pipeline stellt dieselbe
verwaltete Lösung in der Produktion bereit.

***Prüfungsfalle***
> Verwaltete Lösungen gehen in Test und Produktion; nicht verwaltete Lösungen bleiben in der Entwicklung. Fragt eine
> Prüfungsfrage, wie man eine App in der Produktion ändert, lautet die Antwort: in der Entwicklung ändern und eine neue
> Version bereitstellen, nicht in der Produktion bearbeiten.

## Praktische Übungen

Optionale, empfohlene Übungen.

| Übung | Was Sie tun | Voraussetzungen laut Seite |
|---|---|---|
| Microsoft Learn: Verwaltung und Governance in Microsoft Power Platform beschreiben | Das offizielle Modul zu Umgebungen, Sicherheit, Datenschutz und Barrierefreiheit, Überwachung und Pipelines lesen und die Bewertung bearbeiten | Kostenlos; Leseeinheiten mit einer Modulbewertung |
| Power Platform admin center | Umgebungen öffnen und Typen und Regionen ansehen; Sicherheit und Monitor öffnen | Für die meisten Seiten sind Administratorrollen nötig; nutzen Sie einen Testmandanten, niemals ohne Erlaubnis einen Unternehmensmandanten |
| Barrierefreiheitsprüfung in einer Canvas-App | Die Prüfung für eine eigene App ausführen und einen Befund beheben | Ersteller-Zugriff auf Power Apps |

> Kostenhinweis: Verwaltete Umgebungen und Produktionsumgebungen erfordern kostenpflichtige Lizenzen. Nutzen Sie für
> Übungen ausschließlich Testumgebungen.

## Wichtige Konzepte zur Wiederholung

- **Umgebung:** Container und Sicherheitsgrenze für Apps, Flows, Agenten und Daten; ein Mandant, eine Region, keine oder
  eine Dataverse-Datenbank.
- **Umgebungstypen:** Standardumgebung (von allen genutzt, Experimente), Produktion (Geschäftslösungen), Sandbox
  (Entwicklung und Test, kopieren und zurücksetzen), Testumgebung (30 Tage), Entwicklerumgebung (persönlich).
- **Sicherheitsschichten:** Authentifizierung mit Entra ID, Lizenz, Umgebung, Sicherheitsrollen, Unternehmenseinheiten und
  Teams, Zeilen- und Spaltensicherheit.
- **Sicherheitsrolle:** Berechtigungen (Erstellen, Lesen, Schreiben, Löschen, Anfügen, Anfügen an, Zuweisen, Teilen) mit
  Zugriffsebenen (Nichts, Benutzer, Unternehmenseinheit, Übergeordnet: Untergeordneter Konzernmandant, Organisation);
  mehrere Rollen addieren sich.
- **Unternehmenseinheit:** gruppiert Benutzer und Daten nach Abteilung in einer Hierarchie unter der
  Stammunternehmenseinheit.
- **Teams:** Besitzerteam (besitzt Zeilen, hat Rollen), Zugriffsteam (gibt einzelne Datensätze frei),
  Microsoft Entra-Gruppenteam (Mitgliedschaft aus Entra).
- **Sicherheit auf Spaltenebene:** Spaltensicherheitsprofile steuern je Spalte Lesen, Demaskierte lesen, Update und
  Erstellen.
- **App-Freigabe und Datenzugriff:** Eine App freizugeben gewährt keinen Datenzugriff; das tun Sicherheitsrollen.
- **Datenrichtlinien:** Konnektorgruppen „Geschäftlich“, „Nicht geschäftlich“ und „Blockiert“; geschäftliche und nicht
  geschäftliche Konnektoren dürfen in einer App oder einem Flow nicht gemischt werden; Mandanten- und Umgebungsebene.
- **Datenschutz:** Anfragen betroffener Personen (ermitteln, zugreifen, berichtigen, einschränken, löschen, exportieren)
  mit Verwaltungswerkzeugen bearbeiten; Microsoft Trust Center und Service Trust Portal für Microsofts eigene Datenschutz-
  und Compliance-Informationen.
- **Barrierefreiheit:** WCAG als Richtlinie; Barrierefreiheitsprüfung, AccessibleLabel, Tastaturzugriff, Kontrast,
  Überschriften, Untertitel.
- **Überwachung:** Monitor (Zustand von Apps, Flows, Agenten), Dataverse-Analyse, Sicherheitsbewertung, Einblicke der
  verwalteten Umgebungen.
- **ALM:** Lösungen (nicht verwaltet in der Entwicklung, verwaltet in Test und Produktion), bereitgestellt über Pipelines
  mit Phasen und Genehmigungen; Pipeline-Ziele müssen verwaltete Umgebungen sein.

## Abgedeckte Prüfungsinhalte (Microsoft PL-900 Skills Measured)

**Domäne 2: Microsoft Power Platform-Umgebung verwalten (20-25 %)**

- 2.2 Beschreiben der Verwaltung und Governance von Microsoft Power Platform
