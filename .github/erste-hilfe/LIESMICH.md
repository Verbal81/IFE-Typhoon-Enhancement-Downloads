# Automatische erste Hilfe

Bei jeder **neuen Meldung** (Issue) in diesem Repo läuft die Automatik `Erste Hilfe`. Meldungen mit dem Label `hinweis` (Verbesserungsideen) bekommen nur einen kurzen Dank. Für alle anderen gilt:

1. Sie liest die Meldung und das Wissen aus [`WISSEN.md`](WISSEN.md).
2. Claude schreibt eine kurze erste Hilfe auf Deutsch als Kommentar unter die Meldung. Die Antwort ist als „Typhoon Support, automatisch mit KI erstellt“ gekennzeichnet und gibt sich nicht als Carlo aus.
3. Die Meldung bekommt das Label `erste-hilfe`.
4. Ist das Problem unklar, liegt ein Fehler im Mod nahe oder wäre eine neue Version nötig, bekommt die Meldung zusätzlich das Label **`carlo-gefragt`** und der Kommentar erwähnt **@Verbal81**. Dadurch kommt eine GitHub-Benachrichtigung.

Die Automatik **antwortet nur**. Sie baut keine Installer, lädt nichts hoch und ändert nichts an Releases.

## Einrichten (einmalig)

- **API-Schlüssel:** Unter *Settings > Secrets and variables > Actions > New repository secret* ein Secret
  mit dem Namen `ANTHROPIC_API_KEY` anlegen. Den Schlüssel gibt es unter https://platform.claude.com (Konto bei der Claude Console,
  getrennt vom claude.ai-Abo). Kosten: grob wenige Cent pro Meldung.
- **Ohne Schlüssel** postet die Automatik eine feste Checkliste mit den häufigsten Ursachen und fragt immer Carlo dazu.

## Benachrichtigungen

- Als Besitzer bekommst du für jede neue Meldung eine GitHub-Benachrichtigung (E-Mail bzw. GitHub-App), solange du das Repo beobachtest
  (*Watch* oben rechts, mindestens „Participating and @mentions“ für die `carlo-gefragt`-Fälle, „All Activity“ für alle Meldungen).
- Alle Meldungen, die dich brauchen: Issues mit dem Label `carlo-gefragt`.

## Wissen ändern

`WISSEN.md` auf GitHub öffnen, Stift anklicken, ändern, speichern. Gilt ab der nächsten Meldung.
Bei neuen Versionen bitte dort die Zeile „Aktuelle Versionen“ anpassen.
