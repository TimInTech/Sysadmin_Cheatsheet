# Windows 11: Programme installieren und aktualisieren

[Zur Windows-Übersicht](README.md) · [Windows und Treiber aktualisieren](01_Update_und_Upgrade.md)

Öffne **PowerShell** über das Startmenü. Die Befehle in diesem Kapitel brauchen keine zusätzlichen PowerShell-Module. Bei einer Installation kann Windows nach Administratorrechten fragen.

## Die wichtigsten winget-Befehle

**Jeden Block einzeln ausführen.** Kopiere nur die Aktion, die du gerade brauchst.

### 1. Prüfen, ob winget verfügbar ist

```powershell
winget --version
```

Erscheint eine Versionsnummer, kannst du weitermachen. Bei „Befehl nicht gefunden“ siehe [Wenn winget fehlt](#wenn-winget-fehlt).

### 2. Ein Programm suchen

```powershell
winget search Firefox
```

### 3. Firefox installieren

```powershell
winget install --id Mozilla.Firefox --exact
```

**Firefox ist hier ein konkretes Beispiel.** Für ein anderes Programm zuerst mit `winget search` die richtige Paket-ID ermitteln. Die Firefox-Zeile nicht ausführen, wenn du Firefox nicht installieren möchtest.

### 4. Verfügbare Programmupdates nur anzeigen

```powershell
winget upgrade
```

Dieser Befehl installiert noch nichts.

### 5. Alle verfügbaren Programmupdates installieren

```powershell
winget upgrade --all
```

Starte diesen Befehl nur, wenn du **alle angezeigten Programme** aktualisieren möchtest. Manche Installationsprogramme fragen nach Administratorrechten oder einer Bestätigung.

### 6. Nur Firefox aktualisieren

```powershell
winget upgrade --id Mozilla.Firefox --exact
```

Nur verwenden, wenn Firefox installiert ist. Für andere Programme die passende Paket-ID einsetzen.

## Programme auf einem neuen PC wieder installieren

Auf dem bisherigen PC eine Paketliste auf dem Desktop speichern:

```powershell
winget export --output "$env:USERPROFILE\Desktop\programme.json"
```

Kopiere **programme.json** auf den Desktop des neuen PCs. Dort installierst du die erkannten Programme mit:

```powershell
winget import --import-file "$env:USERPROFILE\Desktop\programme.json"
```

Der Export enthält Paketkennungen, **keine persönlichen Dateien, Programmeinstellungen oder Lizenzschlüssel**. winget meldet Programme, die es nicht zuordnen kann; diese installierst du einzeln.

## Einzelne Installationsdateien

Wenn ein Programm nicht über winget verfügbar ist: Lade die Installationsdatei von der **offiziellen Herstellerseite** herunter, prüfe den Herausgeber im Windows-Dialog und starte die Datei per Doppelklick. Unbekannte Downloadportale und pauschale Installationsskripte sind dafür nicht nötig.

## Microsoft Store und winget

Öffne den **Microsoft Store → Bibliothek → Updates abrufen**. Prüfe Store-Apps separat, auch wenn winget bei einigen Store-Apps Updates anzeigt. Für Windows-Updates und Treiber siehe [Windows 11: Updates und Treiber](01_Update_und_Upgrade.md).

## Wenn winget fehlt

Öffne den **Microsoft Store**, suche **App-Installer** von Microsoft und installiere oder aktualisiere ihn. Schließe PowerShell, öffne sie neu und prüfe:

```powershell
winget --version
```

Hinweise zum gezielten Entfernen vorinstallierter Apps stehen im [Skript-Baukasten](12_Skript_Baukasten_Aufraeumen_und_Datenschutz.md). Das gehört nicht zum normalen Updateablauf.
