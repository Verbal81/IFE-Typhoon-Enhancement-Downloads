# Wissen für die automatische erste Hilfe

Diese Datei liest die automatische erste Hilfe bei jedem Durchlauf. Carlo kann sie jederzeit ergänzen:
Datei auf GitHub öffnen, auf den Stift klicken, Text ändern, speichern. Ab dem nächsten Durchlauf gilt der neue Stand.

## Wofür es hier Support gibt

- Hier gibt es Support **nur für den Typhoon Enhancement (Einsitzer)**.
- Betrifft eine Meldung ein anderes Flugzeug oder Paket, freundlich sagen, dass es hier **nur Support für den Typhoon Enhancement Einsitzer** gibt, und keine weiteren Auskünfte dazu geben. Keine anderen Pakete beim Namen nennen.

## Das Paket

- Das Programm **„Status und Hilfe“** zeigt die installierte Version und erstellt das **Support-ZIP**.
- Aktuelle Version (Stand 11.12.2026): **Enhancement 1.38.36**.
- Downloads gibt es nur auf der Release-Seite dieses Repos:
  https://github.com/Verbal81/IFE-Typhoon-Enhancement-Downloads/releases
  Dort liegt öffentlich gerade noch die Vorabversion **R16 RC3 (Enhancement 1.38.32)**. Neuere Stände verteilt Carlo bis zur Veröffentlichung direkt.
- Diese Versionen nicht verwenden, sie hatten bekannte Fehler: Enhancement **1.38.33** und **1.38.34**.

## Häufige Ursachen

### 1. Veraltete oder fehlerhafte Version
- Version im Programm „Status und Hilfe“ prüfen und mit der aktuellen Version oben vergleichen.
- Vor dem Update den Simulator schließen, danach einmal neu starten.

### 2. PowerShell-Fenster beim Windows-Start
Ein kurz aufblitzendes oder offenes blaues PowerShell-Fenster beim Hochfahren kommt vom **alten Installer bis Enhancement 1.38.32**. Neuere Versionen (ab Enhancement 1.38.35) starten ohne dieses Fenster.
- Lösung: auf die aktuelle Version aktualisieren. Das Fenster ist harmlos.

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
1. Simulator schließen, Enhancement auf den neuesten Stand bringen, Simulator neu starten.
2. Im Programm „Status und Hilfe“ das Support-ZIP erstellen und an die Meldung anhängen.

## Datenschutz
Meldungen und Anhänge sind öffentlich. Das Support-ZIP kann den Windows-Benutzernamen oder Ordnerpfade enthalten. Wer das nicht öffentlich zeigen möchte, schickt das ZIP lieber direkt an Carlo.
