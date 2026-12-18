# Windows 11: Updates und Treiber

[Zur Windows-Übersicht](README.md) · [Programme installieren](02_Standardsoftware_Deployment.md)

![Windows Update, Treiber, Store und Programme in vier Schritten](../assets/windows-neuinstallation.svg)

**So benutzt du diese Seite:** Arbeite die Schritte von oben nach unten ab. Kopiere nur den Befehl für den gerade beschriebenen Schritt.

Diese Befehle funktionieren in **PowerShell**. Öffne PowerShell über das Startmenü. Nur wenn Windows für eine Installation Administratorrechte verlangt, starte sie als Administrator. Für normale Updates brauchst du kein zusätzliches PowerShell-Modul und musst die Ausführungsrichtlinie nicht ändern.

## Windows und Programme per PowerShell aktualisieren

Öffne **Windows PowerShell 5.1 als Administrator**. Speichere offene Arbeiten. Für Windows-Updates wird das zusätzliche Community-Modul PSWindowsUpdate aus der PowerShell Gallery verwendet. Auf verwalteten Firmen-PCs gelten die Vorgaben der IT.

### 1. Modul einmalig installieren

```powershell
Install-Module -Name PSWindowsUpdate -Repository PSGallery -Scope AllUsers
Import-Module PSWindowsUpdate
Add-WUServiceManager -MicrosoftUpdate
```

Bestätige die Installation aus der PowerShell Gallery, wenn du der Quelle vertraust. Bei späteren Sitzungen genügt `Import-Module PSWindowsUpdate`.

### 2. Windows- und Microsoft-Updates installieren

```powershell
Get-WindowsUpdate -MicrosoftUpdate
```

Die Liste zeigt verfügbare Updates. Zur Installation aller angebotenen Updates aus dieser Suche inklusive angebotener Treiber:

```powershell
Get-WindowsUpdate -MicrosoftUpdate -AcceptAll -Install -IgnoreReboot
```

`-IgnoreReboot` verhindert den automatischen Neustart durch das Modul. Windows kann weitere Updates erst nach einem Neustart anbieten. Prüfe den Neustartbedarf mit `Get-WURebootStatus`, starte bei Bedarf selbst neu und wiederhole Schritt 2.

### 3. Programme und verfügbare Store-Pakete aktualisieren

```powershell
winget upgrade
```

Nach Prüfung der Liste:

```powershell
winget upgrade --all --accept-source-agreements --accept-package-agreements
```

Winget erfasst nur erkannte Pakete mit verfügbaren Upgrades. Weitere Store-Apps lassen sich in der Store-Bibliothek aktualisieren.

### 4. Ergebnis prüfen

```powershell
Get-WULastResults
Get-WUHistory | Select-Object -First 30 | Format-Table -AutoSize
```

### Treiber separat prüfen

```powershell
Get-WindowsUpdate -MicrosoftUpdate -UpdateType Driver
```

Optionale Treiber nur bei Bedarf installieren. Dieser Befehl installiert die angebotenen Treiber ohne automatischen Neustart.

```powershell
Get-WindowsUpdate -MicrosoftUpdate -UpdateType Driver -AcceptAll -Install -IgnoreReboot
```

### PowerShell-Skriptdateien ausführen

Einzelne Befehle brauchen keine Änderung der Ausführungsrichtlinie. Für geprüfte lokale Skripte kann auf einem privaten PC die Richtlinie für das aktuelle Fenster gesetzt werden.

```powershell
Get-ExecutionPolicy -List
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Das Skript aus dem [Skript-Baukasten](12_Skript_Baukasten_Aufraeumen_und_Datenschutz.md) lässt sich nach dem Speichern im selben Ordner zunächst als Trockenlauf starten. Öffne PowerShell in diesem Ordner.

```powershell
.\Skript-Baukasten.ps1
```

Für die tatsächliche Ausführung nach Prüfung der ausgewählten Schritte:

```powershell
.\Skript-Baukasten.ps1 -Schritte Apps -Ausfuehren
```

Andere geprüfte Skripte startest du mit ihrem jeweiligen Dateinamen. Gruppenrichtlinien haben Vorrang. Skripte vor dem Start prüfen.

Quellen: [PSWindowsUpdate](https://github.com/mgajda83/PSWindowsUpdate) · [WinGet upgrade](https://learn.microsoft.com/de-de/windows/package-manager/winget/upgrade)

## Alternative über die Windows-Einstellungen

1. **Windows Update öffnen:** Führe diesen Befehl aus, klicke auf **Nach Updates suchen** und installiere angebotene Updates.

   ```powershell
   Start-Process 'ms-settings:windowsupdate'
   ```

2. **Neu starten und nochmals suchen.** Wiederhole das, bis keine wichtigen Updates mehr angeboten werden.
3. **Treiber prüfen:** Öffne **Einstellungen → Windows Update → Erweiterte Optionen → Optionale Updates → Treiberupdates**. Installiere optionale Treiber nur, wenn du sie benötigst oder ein Gerät Probleme macht. Für fehlende Grafik-, Chipsatz- oder Gerätetreiber nutze die offizielle Supportseite des PC- oder Geräteherstellers.
4. **Microsoft Store öffnen:** Gehe zu **Bibliothek → Updates abrufen**. Je nach Store-Version heißt die Schaltfläche etwas anders.
5. **Verfügbare Programmupdates anzeigen:**

   ```powershell
   winget upgrade
   ```

6. **Wenn alle angezeigten Programme aktualisiert werden sollen:**

   ```powershell
   winget upgrade --all
   ```

   Bei manchen Installationsprogrammen erscheinen Rückfragen oder Administratorabfragen.

7. **Persönliche Programme installieren:** Siehe [Programme installieren](02_Standardsoftware_Deployment.md). Lade einzelne Installationsdateien nur von der offiziellen Herstellerseite herunter.

## Während des Betriebs: regelmäßiger Kurzcheck

| Was prüfen? | Befehl oder Weg |
| --- | --- |
| Windows-Updates | `Start-Process 'ms-settings:windowsupdate'` → **Nach Updates suchen** |
| Verfügbare Programmupdates | `winget upgrade` |
| Alle angebotenen Programmupdates | `winget upgrade --all` |
| Microsoft-Store-Apps | Microsoft Store → **Bibliothek → Updates abrufen** |
| Optionale Treiber | Windows Update → **Erweiterte Optionen → Optionale Updates** |

Nach größeren Windows- oder Treiberupdates bei Aufforderung neu starten. `winget upgrade --all` aktualisiert nur Programme, die winget erkennt und für die ein Upgrade verfügbar ist; einzelne Herstellerprogramme können eigene Updates haben.

## Einzelne Programme installieren oder aktualisieren

Jede Aktion hat einen eigenen Codeblock mit Erklärung unter [Programme installieren und aktualisieren](02_Standardsoftware_Deployment.md). Das konkrete Firefox-Beispiel dort nur ausführen, wenn Firefox installiert oder gewünscht ist.

## Wenn eine heruntergeladene PowerShell-Skriptdatei nicht startet

**Nur für `.ps1`-Skriptdateien**, nicht für die oben gezeigten Einzelbefehle. Öffne **Windows PowerShell** und prüfe zuerst:

```powershell
Get-ExecutionPolicy -List
```

Steht bei `MachinePolicy` oder `UserPolicy` etwas anderes als `Undefined`, gilt eine Vorgabe der Organisation. Diese Anleitung kann sie nicht überschreiben. Auf einem privaten PC kannst du die Ausführung **nur für das aktuelle Fenster** erlauben:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned -Force
```

Schließe das Fenster, um diese Freigabe zu beenden. Ist eine **vertrauenswürdige, zuvor geprüfte** Skriptdatei aus dem Internet weiterhin blockiert, kannst du sie gezielt im Explorer per Rechtsklick → **Eigenschaften → Zulassen** freigeben. Wenn Windows eine Meldung zu App-Schutz, SmartScreen oder Administratorrechten zeigt, ist das eine andere Sperre; die Ausführungsrichtlinie behebt sie nicht.

## Wenn winget nicht gefunden wird

Öffne **Microsoft Store**, suche **App-Installer** von Microsoft, installiere oder aktualisiere ihn und öffne danach ein neues PowerShell-Fenster. Prüfe mit `winget --version`. Weitere Hinweise stehen unter [Programme installieren](02_Standardsoftware_Deployment.md).

## Wenn Windows Update fehlschlägt

1. Starte den PC neu und versuche **Nach Updates suchen** erneut.
2. Öffne die integrierte Problembehandlung: `Start-Process 'ms-settings:troubleshoot'` → **Andere Problembehandlungen → Windows Update**.
3. Notiere den angezeigten Fehlercode. Erst danach lohnt sich eine gezielte Reparatur; Cache-Löschung und unbeaufsichtigte Feature-Upgrades gehören nicht zum normalen Updateablauf.

Weitere Reparaturbefehle stehen in [Systemreparatur und Wartung](03_Systemreparatur_und_Wartung.md).
