# Windows 11: Programme installieren

[Zur Windows-Übersicht](README.md) · [Windows und Treiber aktualisieren](01_Update_und_Upgrade.md)

![Beispielprogramme zur Auswahl; ein Codeblock installiert jeweils nur eine App](../assets/windows-programme.svg)

**Das sind Beispiele, keine Pflichtliste.** Wähle nur Apps, die du möchtest. Kopiere jeweils **einen** Befehl in PowerShell und drücke Enter. Warte, bis er fertig ist, bevor du die nächste App auswählst.

## 1. Prüfen, ob winget funktioniert

Öffne PowerShell über das Startmenü und füge diesen Befehl ein:

```powershell
winget --version
```

Erscheint eine Versionsnummer, kannst du Apps installieren. Falls „winget wurde nicht erkannt“ erscheint, siehe [Wenn winget fehlt](#wenn-winget-fehlt).

## 2. Beispiele: eine App installieren

Jeder Block installiert nur die App in seiner Überschrift. Du musst nicht alle Beispiele ausführen.

### Browser: Google Chrome

```powershell
winget install --id Google.Chrome --exact
```

### Browser: Mozilla Firefox

```powershell
winget install --id Mozilla.Firefox --exact
```

### Passwörter: Bitwarden

```powershell
winget install --id Bitwarden.Bitwarden --exact
```

### Videos und Musik: VLC

```powershell
winget install --id VideoLAN.VLC --exact
```

### ZIP-Dateien: 7-Zip

```powershell
winget install --id 7zip.7zip --exact
```

### Office: LibreOffice

```powershell
winget install --id TheDocumentFoundation.LibreOffice --exact
```

### Windows-Zusatzfunktionen: PowerToys

```powershell
winget install --id Microsoft.PowerToys --exact
```

**Hinweis:** Eine installierte App ist damit noch nicht eingerichtet. Bei Bitwarden benötigst du beispielsweise dein eigenes Konto; Passwörter werden durch den Befehl nicht übertragen.

## 3. Andere App suchen

Suche zum Beispiel nach Thunderbird:

```powershell
winget search Thunderbird
```

Die Ausgabe zeigt den exakten Paketnamen und die ID. Damit lässt sich gezielt eine andere App auswählen. Bitte keinen Beispielnamen blind durch einen geratenen Namen ersetzen.

## 4. Programme später aktualisieren

Zuerst nur anzeigen, was verfügbar ist:

```powershell
winget upgrade
```

Wenn **alle angezeigten Programme** aktualisiert werden sollen:

```powershell
winget upgrade --all
```

winget erfasst nicht zwingend jedes installierte Programm. Für Microsoft-Store-Apps zusätzlich **Microsoft Store → Bibliothek → Updates abrufen** prüfen. Für Windows und Treiber siehe [Updates und Treiber](01_Update_und_Upgrade.md).

## 5. Programme auf einen neuen PC übernehmen

**Optional für einen Gerätewechsel.** Auf dem alten PC eine Liste der erkannten Apps auf dem Desktop speichern:

```powershell
winget export --output "$env:USERPROFILE\Desktop\programme.json"
```

Die Datei `programme.json` auf den Desktop des neuen PCs kopieren. Dort nur ausführen, wenn die Liste geprüft wurde und die enthaltenen Apps gewünscht sind:

```powershell
winget import --import-file "$env:USERPROFILE\Desktop\programme.json"
```

Die Liste enthält keine persönlichen Dateien, Programmeinstellungen oder Lizenzschlüssel. Nicht erkannte Apps müssen einzeln installiert werden.

## Wenn winget fehlt

Öffne **Microsoft Store**, suche **App-Installer** von Microsoft und installiere oder aktualisiere ihn. Schließe PowerShell, öffne sie neu und prüfe erneut mit `winget --version`.

## Wenn eine App nicht über winget verfügbar ist

Lade die Installationsdatei von der **offiziellen Herstellerseite** herunter. Prüfe den Herausgeber im Windows-Dialog und starte die Datei per Doppelklick. Zusätzliche Skriptfreigaben sind dafür nicht erforderlich.
