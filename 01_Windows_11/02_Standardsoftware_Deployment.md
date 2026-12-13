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

## 3. Programme später aktualisieren

Zuerst nur anzeigen, was verfügbar ist:

```powershell
winget upgrade
```

Wenn **alle angezeigten Programme** aktualisiert werden sollen:

```powershell
winget upgrade --all
```

winget erfasst nicht zwingend jedes installierte Programm. Für Microsoft-Store-Apps zusätzlich **Microsoft Store → Bibliothek → Updates abrufen** prüfen. Für Windows und Treiber siehe [Updates und Treiber](01_Update_und_Upgrade.md).

## Weitere Programme und ein Gerätewechsel

Für eine andere App kannst du sie mit `winget search` suchen. Wenn du eine ganze Programmliste auf einen neuen PC übernehmen möchtest, folge der [Ersteinrichtungs-Checkliste](../11_Ersteinrichtung/01_Checkliste_Windows_und_Ubuntu.md#4-programme-installieren). Das ist ein optionaler Schritt für die Person, die den Rechner einrichtet.

## Wenn winget fehlt

Öffne **Microsoft Store**, suche **App-Installer** von Microsoft und installiere oder aktualisiere ihn. Schließe PowerShell, öffne sie neu und prüfe erneut mit `winget --version`.

## Wenn eine App nicht über winget verfügbar ist

Lade die Installationsdatei von der **offiziellen Herstellerseite** herunter. Prüfe den Herausgeber im Windows-Dialog und starte die Datei per Doppelklick. Zusätzliche Skriptfreigaben sind dafür nicht erforderlich.
