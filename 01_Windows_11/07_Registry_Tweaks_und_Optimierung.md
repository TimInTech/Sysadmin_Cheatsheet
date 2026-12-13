# Windows 11: Update-Einstellungen und Registry

[Zur Windows-Übersicht](README.md) · [Einfacher Updateablauf](01_Update_und_Upgrade.md)

Für einen privat eingerichteten PC sind **Windows Update und die normalen Einstellungen** der richtige Weg. Die Registry muss für Updates nicht geändert werden. Diese Seite enthält deshalb keine Befehle, die automatische Sicherheitsupdates abschalten oder Hardwareprüfungen umgehen.

## Updates prüfen

```powershell
Start-Process 'ms-settings:windowsupdate'
```

Dort **Nach Updates suchen** wählen. Neustarts und aktive Nutzungszeiten lassen sich in den Windows-Update-Einstellungen festlegen.

## Wenn ein Upgrade nicht angeboten wird

1. Prüfe unter **Einstellungen → Windows Update**, ob Windows einen konkreten Grund nennt.
2. Prüfe die Kompatibilität mit der offiziellen **PC-Integritätsprüfung** von Microsoft und den Support-Hinweisen des Geräteherstellers.
3. Sichere persönliche Daten und den BitLocker-Wiederherstellungsschlüssel, bevor du ein größeres Upgrade beginnst.

Ein Registry-Bypass kann die Hardware-Anforderungen nicht erfüllen und macht einen Rechner nicht automatisch kompatibel. Nutze ihn nicht als allgemeinen Update-Befehl. Für gezielte Reparaturen siehe [Systemreparatur und Wartung](03_Systemreparatur_und_Wartung.md).
