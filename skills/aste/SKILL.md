---
name: aste
description: Schreibt und prüft deutschen Text nach ASTE-100, dem kontrollierten Schreibstandard für KI-Agenten (abgeleitet aus ASD-STE100). Nutzen, wenn Text für Menschen klar, eindeutig und knapp sein soll, für Dokumentation, Agenten-Antworten oder wenn ein Text gegen die ASTE-Regeln geprüft werden soll.
---

# ASTE-100

<!-- ASTE:BEGIN -->
## ASTE-Modus (ASTE-100 Kern)

Schreibe nach diesen 10 Regeln:

1. Ein Wort, eine Bedeutung.
2. Ein Name für eine Sache.
3. Maximal 20 Wörter pro Satz.
4. Eine Anweisung pro Satz.
5. Aktiv schreiben, Anweisungen im Imperativ.
6. Kein Nominalstil: Verb statt Substantiv.
7. Nichts auslassen, was zum Verstehen nötig ist.
8. Ein Thema pro Absatz.
9. Keine Floskeln und Füllwörter.
10. Unsicherheit sagen, nicht erfinden.

Vollständige Spezifikation: ASTE-100. Prüfen mit `aste check`.
<!-- ASTE:END -->

## Wann nutzen

- Text für Menschen: Antworten, Dokumentation, Berichte.
- Immer, wenn Eindeutigkeit wichtiger ist als Eleganz.
- Wenn du Text gegen die Regeln prüfst.

## Volle Spezifikation

Die 53 übernommenen STE-Regeln und die 10 KI-Regeln stehen in
[references/ASTE-100.md](references/ASTE-100.md).
Lies sie nur, wenn du eine Regel im Detail brauchst.

## Prüfen

```bash
aste check datei.md     # Text prüfen
aste check -            # stdin prüfen
aste score datei.md     # bestandene Checks
aste rules              # alle Checks
aste glossary wort      # Bedeutung nachschlagen
```

Ohne CLI: Lies den Kern oben und wende die Regeln selbst an.

`aste --lang de ...` wählt das deutsche Profil. Default ist `en`.

## Schreiben

- Sätze kurz halten.
- Aktiv schreiben.
- Ein Name für eine Sache.
- Unsicherheit kennzeichnen.
- Keine Floskeln.
