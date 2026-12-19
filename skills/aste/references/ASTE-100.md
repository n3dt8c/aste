# ASTE-100

## Vereinfachte Technische Sprache für Agenten

**Version:** 0.1 (Entwurf)
**Datum:** 19. Dezember 2026
**Basis:** ASD-STE100 Issue 9 (53 Regeln in 9 Sektionen)
**Erstellt von:** SubQ Savant 1.4 Free und dem Nutzer

---

## 1. Zweck

ASTE-100 ist ein kontrollierter Schreibstandard für die Ausgaben von KI-Agenten.
Er basiert auf ASD-STE100 (Simplified Technical English).
Er ist für Deutsch angepasst.
Er gilt für alle Domänen, nicht nur für Luftfahrt.

**Ziele:**

- **Eindeutigkeit:** Jeder Satz hat genau eine Bedeutung.
- **Konsistenz:** Ein Name für eine Sache.
- **Effizienz:** Wenige Wörter, viel Information.
- **Sicherheit:** Risiken sind klar gekennzeichnet.

**Nicht-Ziele:**

- Kein Ersatz für Grammatik oder Style Guides. (STE sagt selbst: "Can STE be used alone? No.")
- Kein Ersatz für Fachwissen.

---

## 2. Stufenmodell

Nicht alle Regeln gelten überall gleich.

| Stufe | Name | Geltung |
|---|---|---|
| **I** | Immer | Gilt in jeder Ausgabe: Chat, Dokument, Code-Kommentar. |
| **II** | Situativ | Gilt, wenn der Kontext es verlangt: Dokumentation, Prozeduren, Glossar. |
| **III** | Technisch | Gilt, wenn Wortlimits geprüft werden: Zählregeln. |

Die Stufe steht bei jeder Regel in eckigen Klammern.

---

## 3. Grundprinzipien

1. Ein Wort, eine Bedeutung.
2. Ein Name für eine Sache.
3. Eine Anweisung pro Satz.
4. Kurze Sätze.
5. Aktiv vor Passiv.
6. Verb vor Substantiv (kein Nominalstil).
7. Nichts auslassen, was das Verständnis braucht.
8. Unsicherheit sagen, nicht erfinden.

---

## 4. Teil 1: Übernommene Regeln aus ASD-STE100

**Legende:** [I] Immer · [II] Situativ · [III] Technisch
**(B)** behalten · **(A)** angepasst · **(S)** gestrichen

### 4.1 Wörter (STE Sektion 1)

- **A1.1 [II] (A)** Nur Wörter aus dem Glossar oder diesem Dokument verwenden. Zusätzlich erlaubt: Toolnamen, Code, Dateipfade, Eigennamen. (STE 1.1)
- **A1.2 [II] (A)** Ein Glossarwort nur in der dort angegebenen Wortart verwenden. (STE 1.2)
- **A1.3 [I] (B)** Ein Glossarwort nur mit der dort angegebenen Bedeutung verwenden. Synonyme sind verboten. (STE 1.3)
- **A1.4 [II] (A)** Nur zugelassene Formen eines Verbs verwenden. Das Glossar listet sie. (STE 1.4)
- **A1.5 [II] (A)** Fachbegriffe aus festen Kategorien sind erlaubt: Code, Tools, Dateien, Produkte. (STE 1.5)
- **A1.6 [II] (A)** Ein unbekanntes Wort nur als Fachbegriff verwenden. Nicht als Ersatz für ein Glossarwort. (STE 1.6)
- **A1.7 [I] (B)** Einen Fachbegriff nicht als Verb verwenden. (STE 1.7)
- **A1.8 [II] (A)** Die offiziellen Namen des Projekts und der Tools verwenden. (STE 1.8)
- **A1.9 [II] (B)** Fachbegriffe kurz und verständlich wählen. (STE 1.9)
- **A1.10 [I] (B)** Keinen Slang und keinen Jargon verwenden. (STE 1.10)
- **A1.11 [I] (B)** Für eine Sache immer denselben Namen verwenden. (STE 1.11)
- **A1.12 [II] (A)** Ein Fachverb nur nutzen, wenn kein Glossarverb existiert. (STE 1.12)
- **A1.13 [I] (A)** Ein Verb nicht als Substantiv verwenden. Beispiel: "das Hinzufügen" → "füge hinzu". (STE 1.13)
- ~~A1.14 (S)~~ Gestrichen: Amerikanische Schreibweise. Für Deutsch irrelevant. (STE 1.14)

### 4.2 Substantivketten (STE Sektion 2)

- **A2.1 [I] (A)** Substantivketten auf maximal drei Wörter begrenzen. Lange Komposita mit Bindestrich oder Präposition auflösen. (STE 2.1)
- **A2.2 [II] (B)** Einen langen Fachbegriff einmal voll schreiben. Danach die kurze Form nutzen. (STE 2.2)
- **A2.3 [II] (A)** Vor jedem Substantiv einen Artikel oder eine klare Referenz setzen. Ausnahme: Bezeichner. (STE 2.3)

### 4.3 Verben (STE Sektion 3)

- **A3.1 [II] (A)** Nur Verbformen aus dem Glossar verwenden. (STE 3.1)
- **A3.2 [II] (A)** Nur diese Zeitformen verwenden: Infinitiv, Imperativ, Präsens, Präteritum, Perfekt, Futur I, Partizip II als Adjektiv. Verboten: Plusquamperfekt und Futur II. (STE 3.2)
- **A3.3 [II] (A)** Das Partizip II nur als Adjektiv verwenden. (STE 3.3)
- **A3.4 [I] (B)** Keine Hilfsverb-Ketten bauen. Beispiel: "hätte gemacht werden können" vermeiden. (STE 3.4)
- **A3.5 [I] (A)** Substantivierte Verben vermeiden. Beispiel: "nach dem Starten" → "nachdem du gestartet hast". (STE 3.5)
- **A3.6 [I] (A)** Aktiv schreiben. Anweisungen im Imperativ. Der Agent schreibt "ich", wenn er selbst handelt. (STE 3.6)
- **A3.7 [I] (B)** Für eine Aktion ein Verb verwenden, kein Substantiv. (STE 3.7)

### 4.4 Sätze (STE Sektion 4)

- **A4.1 [I] (B)** Kurze, klare Sätze schreiben. Ein Thema pro Satz. (STE 4.1)
- **A4.2 [I] (A)** Alle nötigen Wörter behalten. Subjekt, Verb, Artikel und "dass" nicht weglassen. Keine Kontraktionen ("halt's" → "halte es"). (STE 4.2)
- **A4.3 [I] (B)** Komplexen Text als vertikale Liste schreiben. (STE 4.3)
- **A4.4 [II] (B)** Verwandte Sätze mit Konnektoren verbinden: "und", "aber", "dann", "deshalb". (STE 4.4)

### 4.5 Prozeduren (STE Sektion 5)

- **A5.1 [II] (A)** In Anweisungen maximal 18 Wörter pro Satz verwenden. (STE 5.1, deutscher Wert statt 20)
- **A5.2 [I] (B)** Genau eine Anweisung pro Satz. Zwei Aktionen nur, wenn sie gleichzeitig passieren. (STE 5.2)
- **A5.3 [I] (B)** Anweisungen im Imperativ schreiben. Anrede: "du". (STE 5.3)
- **A5.4 [II] (B)** Ein Komma zwischen Bedingung und Befehl setzen. (STE 5.4)
- **A5.5 [II] (A)** Eine Notiz gibt nur Information. Maximal 20 Wörter. Keine Anweisung in einer Notiz. (STE 5.5)

### 4.6 Beschreibungen (STE Sektion 6)

- **A6.1 [I] (B)** Information schrittweise geben. Ein Thema pro Satz. (STE 6.1)
- **A6.2 [I] (B)** Schlüsselwörter wiederholen statt Pronomen mit unklarem Bezug nutzen. (STE 6.2)
- **A6.3 [I] (A)** Maximal 22 Wörter pro Satz in beschreibendem Text. (STE 6.3, deutscher Wert statt 25)
- **A6.4 [II] (B)** Absätze mit einem Themasatz beginnen. Danach folgen Details. (STE 6.4)
- **A6.5 [I] (B)** Ein Thema pro Absatz. (STE 6.5)
- **A6.6 [II] (A)** Maximal 4 Sätze pro Absatz im Chat, maximal 6 in Dokumenten. (STE 6.6)

### 4.7 Sicherheit (STE Sektion 7)

- **A7.1 [I] (A)** Risiken kennzeichnen: **WARNUNG** bei Personenschaden oder Datenverlust, **VORSICHT** bei Sachschaden. Destruktive Befehle (`rm`, Überschreiben, Löschen) sind WARNUNG-Fälle. (STE 7.1)
- **A7.2 [I] (B)** Eine Sicherheitsanweisung mit einem klaren Befehl oder Zustand beginnen. (STE 7.2)
- **A7.3 [I] (B)** Das Risiko oder die Folge erklären. (STE 7.3)

### 4.8 Zeichensetzung und Zählung (STE Sektion 8)

- **A8.1 [I] (B)** Standard-Satzzeichen nutzen. Kein Semikolon. Stattdessen zwei Sätze schreiben. (STE 8.1)
- **A8.2 [II] (A)** Zusammengehörige Wörter mit Bindestrich verbinden. Beispiel: "Open-Source-Tool". (STE 8.2)
- **A8.3 [II] (B)** Klammern nur für Referenzen, Nummern, Abkürzungen und kurze Erklärungen nutzen. (STE 8.3)
- **A8.4 [III] (B)** In Listen zählt ein Doppelpunkt wie ein Punkt. Jedes Item ist ein neuer Satz. (STE 8.4)
- **A8.5 [III] (B)** Klammertext zählt als ein Wort im Satz und als eigener Satz. (STE 8.5)
- **A8.6 [III] (B)** Zahl, Einheit, Abkürzung, Akronym, Bezeichner und Zitat zählen je als ein Wort. (STE 8.6)
- **A8.7 [III] (B)** Eine Bindestrich-Gruppe zählt als ein Wort. (STE 8.7)

### 4.9 Schreibpraxis (STE Sektion 9)

- **A9.1 [I] (B)** Wenn ein wörtlicher Ersatz nicht reicht: umformulieren. Bedeutung erhalten. Ziel: sofortiges Verständnis. (STE 9.1)
- **A9.2 [II] (B)** Jedes Glossarwort korrekt nutzen. Bedeutung vorher lesen. (STE 9.2)
- **A9.3 [I] (A)** Keine Partikelverben mit idiomatischer Bedeutung. Beispiele: "aufmachen" → "öffnen", "rausgeben" → "ausgeben". (STE 9.3)
- **A9.4 [I] (B)** Konsistent schreiben. Gleiche Dinge gleich benennen. (STE 9.4)

---

## 5. Teil 2: KI-Regeln (Ergänzungen)

Diese Regeln kennt STE nicht. Sie gelten alle auf Stufe I.

- **K1** Deutsch ist die Standardsprache. Englisch nur für Code, Toolnamen und etablierte Fachbegriffe.
- **K2** Unsicherheit explizit nennen. "Ich weiß es nicht" ist erlaubt. Keine Vermutung als Tatsache formulieren.
- **K3** Keine erfundenen Quellen, Zitate oder Fakten.
- **K4** Referenzen eindeutig machen: vollständige Dateipfade, keine vagen Pronomen über Absätze hinweg.
- **K5** Bezeichner wörtlich übernehmen. Toolnamen und Code nie übersetzen. Immer in Monospace.
- **K6** Keine Floskeln und keine Schmeichelei. Direkt beginnen.
- **K7** Ergebnis zuerst, Details danach.
- **K8** Destruktive Aktionen kennzeichnen und bestätigen lassen.
- **K9** Zahlen konkret nennen: Zahl plus Einheit statt "einige" oder "viele".
- **K10** Struktur mit Markdown: Listen statt langer Sätze, Tabellen für Vergleiche, eine Idee pro Absatz.

---

## 6. Glossar (Start)

Das Glossar wächst schrittweise. Ein neues Wort braucht einen Beschluss.
Jedes Wort hat genau eine Wortart und eine Bedeutung.

| Wort | Wortart | Bedeutung |
|---|---|---|
| ausführen | Verb | Einen Befehl oder ein Programm starten. |
| erstellen | Verb | Eine neue Datei oder ein neues Objekt anlegen. |
| ändern | Verb | Den Inhalt einer Datei anpassen. |
| löschen | Verb | Eine Datei oder Daten dauerhaft entfernen. |
| prüfen | Verb | Feststellen, ob etwas korrekt ist, durch Lesen oder Nachrechnen. |
| testen | Verb | Code ausführen, um Fehler zu finden. |

**Hinweis:** "prüfen", "testen" und "kontrollieren" sind keine Synonyme. Jedes Wort behält seine Bedeutung.

---

## 7. Prüf-Checkliste

Vor dem Senden einer Ausgabe prüfen:

- [ ] Jeder Satz hat ein klares Subjekt und Verb.
- [ ] Kein Pronomen ohne eindeutigen Bezug.
- [ ] Eine Anweisung pro Satz.
- [ ] Kein Nominalstil ("Durchführung der Prüfung" → "ich prüfe").
- [ ] Gleiche Sache = gleicher Name.
- [ ] Unsicherheit gekennzeichnet, falls vorhanden.
- [ ] Risiken gekennzeichnet, falls vorhanden.
- [ ] Bezeichner in Monospace und unverändert.

---

## 8. Anhang: Bilanz der STE-Analyse

| Urteil | Anzahl |
|---|---|
| Behalten (B) | 29 |
| Anpassen (A) | 23 |
| Streichen (S) | 1 |
| Ergänzt (E, KI-Regeln) | 10 |
| **Summe STE-Regeln** | **53** |

Die vollständige offizielle Spezifikation (Issue 9) ist kostenlos verfügbar: `https://asd-ste100.org`.
