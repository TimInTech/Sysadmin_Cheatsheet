# Windows 11: Programme installieren und aktualisieren

[Zur Windows-Übersicht](README.md) · [Windows und Treiber aktualisieren](01_Update_und_Upgrade.md)

Öffne **PowerShell** über das Startmenü. Die Befehle in diesem Kapitel brauchen keine zusätzlichen PowerShell-Module. Bei einer Installation kann Windows nach Administratorrechten fragen.

## Die wichtigsten winget-Befehle

```powershell
# Ist winget verfügbar?
winget --version

# Programm suchen
winget search Firefox

# Programm installieren
winget install --id Mozilla.Firefox --exact

# Verfügbare Programmupdates anzeigen
winget upgrade

# Alle verfügbaren Programmupdates installieren
winget upgrade --all

# Nur Firefox aktualisieren
winget upgrade --id Mozilla.Firefox --exact
```

`winget upgrade` zeigt zuerst die verfügbaren Updates. `winget upgrade --all` startet die Installationen; Rückfragen einzelner Installationsprogramme sind möglich. winget erfasst nicht zwingend jedes installierte Programm.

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
