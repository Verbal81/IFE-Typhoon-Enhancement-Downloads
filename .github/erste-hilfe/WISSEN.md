# Wissen für die automatische erste Hilfe

Diese Datei liest die Automatik bei jeder neuen Meldung. Carlo kann sie jederzeit ergänzen:
Datei auf GitHub öffnen, auf den Stift klicken, Text ändern, speichern. Ab der nächsten Meldung gilt der neue Stand.

## Die Pakete

- **Typhoon Enhancement** ist der Einsitzer. **TWIN** ist der Zweisitzer.
- Beide teilen sich einen **Hintergrund-Helfer** und die **Tastenbelegung**.
- Das Programm **„Status und Hilfe“** zeigt die installierten Versionen und erstellt das **Support-ZIP**.
- Aktuelle Versionen (Stand 11.12.2026): **Enhancement 1.38.36** und **TWIN 1.0.37**.
- Downloads gibt es nur auf der Release-Seite dieses Repos:
  https://github.com/Verbal81/IFE-Typhoon-Enhancement-Downloads/releases
  Dort liegt öffentlich gerade noch die Vorabversion **R16 RC3 (Enhancement 1.38.32)**. Neuere Stände verteilt Carlo bis zur Veröffentlichung direkt.
- **TWIN liegt nicht öffentlich auf GitHub.** TWIN-Updates bekommt man direkt von Carlo. Meldungen zu TWIN sind hier trotzdem richtig.
- Diese Versionen nicht verwenden, sie hatten bekannte Fehler: Enhancement **1.38.33** und **1.38.34**, TWIN **1.0.34** und **1.0.35**.

## Häufige Ursachen

### 1. Nur eines der beiden Pakete aktualisiert (häufigste Ursache)
Wer Einsitzer und TWIN hat, muss **immer beide** auf den neuesten Stand bringen, weil sie sich Helfer und Tastenbelegung teilen.
- Reihenfolge: **zuerst Enhancement, dann TWIN**.
- Vorher den Simulator schließen. Danach den Simulator einmal neu starten.
- Typische Anzeichen: Tasten gehen nicht mehr, Displays oder Zusatzfunktionen fehlen, Setup bricht ab, z. B. mit „SuiteStart.exe fehlt“ (das passiert mit Enhancement 1.38.33 bei älterem TWIN; Lösung: neueste Enhancement-Version, dann neueste TWIN-Version).
- Versionen prüfen: im Programm „Status und Hilfe“.

### 2. PowerShell-Fenster beim Windows-Start
Ein kurz aufblitzendes oder offenes blaues PowerShell-Fenster beim Hochfahren kommt vom **alten Installer bis Enhancement 1.38.32 / TWIN 1.0.33**. Die neuen Versionen (ab Enhancement 1.38.35 / TWIN 1.0.36) starten ohne dieses Fenster.
- Lösung: auf die aktuellen Versionen aktualisieren (Reihenfolge wie oben). Das Fenster ist harmlos.

### 3. MSFS wechselt von selbst das Steuerungsprofil
Der Simulator stellt manchmal eigenständig ein anderes Steuerungsprofil ein, dann passen Tasten oder Joystick nicht mehr.
- Im Simulator unter **Optionen > Steuerung** prüfen, welches Profil für das Gerät aktiv ist, und das richtige Profil wieder auswählen.
- Bleibt das Problem, bitte das Support-ZIP anhängen, dann schaut Carlo genauer.

### 4. Virenscanner oder Windows-Warnung beim Installieren
Die Setup-Dateien sind (noch) nicht digital signiert. Darum zeigt Windows SmartScreen „Der Computer wurde durch Windows geschützt“ oder „Unbekannter Herausgeber“, und mancher Virenscanner schlägt vorsichtshalber Alarm. Das ist ein Fehlalarm.
- Die Datei nur von der Release-Seite oben laden.
- Echtheit prüfen: PowerShell im Download-Ordner öffnen und `Get-FileHash .\DATEINAME.msi -Algorithm SHA256` eingeben. Die Zahl muss genau mit der Datei `SHA256SUMS.txt` auf der Release-Seite übereinstimmen.
- Stimmt sie: bei SmartScreen „Weitere Informationen“ und dann „Trotzdem ausführen“.
- **Den Virenschutz bitte nicht abschalten.** Löscht der Scanner die Datei, ein Bildschirmfoto mit dem Namen der Erkennung schicken (bei Defender: Windows-Sicherheit > Viren- & Bedrohungsschutz > Schutzverlauf). Dann meldet Carlo den Fehlalarm beim Hersteller.

## Allgemeine erste Schritte, wenn nichts davon passt
1. Simulator schließen, beide Pakete auf den neuesten Stand bringen (erst Enhancement, dann TWIN), Simulator neu starten.
2. Im Programm „Status und Hilfe“ das Support-ZIP erstellen und an die Meldung anhängen.

## Datenschutz
Meldungen und Anhänge sind öffentlich. Das Support-ZIP kann den Windows-Benutzernamen oder Ordnerpfade enthalten. Wer das nicht öffentlich zeigen möchte, schickt das ZIP lieber direkt an Carlo.
