# Automatische erste Hilfe

**Support gibt es hier nur für den Typhoon Enhancement (Einsitzer).**

Läuft ohne Zusatzkosten: GitHub Actions ist für öffentliche Repos kostenlos, und die Antworten schreibt Claude über Carlos bestehendes Abo.

## Ablauf

1. **Sofort (GitHub, kostenlos):** Eine neue Meldung bekommt eine kurze Eingangsbestätigung und das Label `wartet-auf-erste-hilfe`.
   Meldungen mit dem Label `hinweis` (Verbesserungsideen) bekommen nur einen kurzen Dank.
2. **Zweimal täglich, gegen 9 und 19 Uhr (geplante Aufgabe in Carlos Claude-Projekt):** Claude sucht Meldungen mit `wartet-auf-erste-hilfe`,
   liest [`WISSEN.md`](WISSEN.md) und schreibt eine kurze erste Hilfe auf Deutsch darunter. Danach wird das Label zu `erste-hilfe`.
3. **Carlo wird dazugeholt**, wenn der Fall unklar ist, ein Fehler im Mod naheliegt oder eine neue Version nötig wäre:
   Label `carlo-gefragt` und Erwähnung von @Verbal81. Zusätzlich meldet die geplante Aufgabe neue Meldungen im Claude-Projekt.

Die Antworten sind als „Typhoon Support, automatisch mit KI erstellt“ gekennzeichnet. Sie erscheinen unter Carlos
GitHub-Konto, weil die geplante Aufgabe mit seinem Zugang schreibt.

Die Automatik **antwortet nur**. Sie baut keine Installer, lädt nichts hoch und ändert nichts an Releases.

## Wissen ändern

`WISSEN.md` auf GitHub öffnen, Stift anklicken, ändern, speichern. Gilt ab dem nächsten Durchlauf.
Bei neuen Versionen bitte dort die Zeile „Aktuelle Versionen“ anpassen.
