# 09 BitLocker und TPM (Windows 11)

**Fortgeschrittenes Kapitel:** Die Laufwerksbuchstaben und Schutzmechanismen vor jedem Befehl prüfen. Die Befehle hier sind keine allgemeine Installations- oder Update-Checkliste.

BitLocker schuetzt Windows-Systemlaufwerke und Datenlaufwerke, kann bei Firmware-, TPM- oder Boot-Aenderungen aber auch legitime Admins aussperren. Erst pruefen, dann entsperren oder Schutz kurzzeitig pausieren.

Quellen:

- Microsoft Learn: <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/manage-bde>
- Microsoft Learn BitLocker Operations Guide: <https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/operations-guide>

## 1. Status und Schutzmechanismen pruefen

```powershell
# BitLocker-Status über PowerShell-Cmdlet und CLI
Get-BitLockerVolume
manage-bde -status

# Schutzmechanismen fuer C: anzeigen
manage-bde -protectors -get C:

# TPM-Status in PowerShell pruefen
Get-Tpm
```

Pruefpunkte:

- Ist der Schutz fuer das richtige Laufwerk aktiv?
- Gibt es einen Recovery-Key oder eine Recovery-ID?
- Ist TPM aktiv, bereit und im erwarteten Zustand?

## 2. Recovery-Key sichern und verifizieren

> **Warnung:** Ohne verifizierten Recovery-Key kann ein TPM-, Firmware- oder Boot-Fehler zum Datenverlust fuehren. Recovery-Keys niemals in Tickets, Chatverlaeufen oder Klartext-Notizen ablegen.

```powershell
# Recovery-Protectoren anzeigen, ohne neue Secrets zu erzeugen
manage-bde -protectors -get C:

# Recovery-Key nach Organisationsstandard sichern, z.B. AD/Azure AD/MDM oder Offline-Tresor
# Danach mit einem zweiten Admin oder separatem Konto verifizieren.
```

Verifikation:

```powershell
# Recovery-ID erneut anzeigen und mit dem dokumentierten Eintrag abgleichen
manage-bde -protectors -get C:
```

Rollback:

- Wenn kein gueltiger Recovery-Key nachweisbar ist, keine Firmware-, TPM-, BIOS/UEFI- oder Bootloader-Aenderungen durchfuehren.
- Wartung verschieben, bis der Key sicher abgelegt und wieder auffindbar ist.

## 3. Schutz fuer Wartung kurzzeitig pausieren

Das ist sinnvoll vor BIOS/UEFI-Updates, Bootloader-Reparaturen oder TPM-relevanten Aenderungen.

> **Warnung:** Suspend reduziert den Schutz des Laufwerks bis zum naechsten Resume oder Neustartfenster. Nur fuer ein enges Wartungsfenster verwenden und danach verifizieren.

```powershell
# Schutz bis zum naechsten Neustart pausieren
manage-bde -protectors -disable C: -RebootCount 1

# Status kontrollieren
manage-bde -status C:
```

Verifikation nach der Wartung:

```powershell
# Schutz wieder aktivieren
manage-bde -protectors -enable C:

# Schutzstatus pruefen
manage-bde -status C:
```

Rollback:

```powershell
# Falls die Wartung abgebrochen wurde, Schutz sofort wieder einschalten
manage-bde -protectors -enable C:
```

## 4. Datenlaufwerk entsperren

**Nur für das eigene Laufwerk und mit vorhandenem Wiederherstellungsschlüssel.** Die Laufwerksbuchstaben sind auf jedem PC anders. Öffne das gesperrte Laufwerk im Explorer und gib den Wiederherstellungsschlüssel in der Windows-Abfrage ein. Den Schlüssel nicht in Chats oder eine geteilte PowerShell kopieren.

## 5. BitLocker deaktivieren

Das Entschlüsseln eines Laufwerks dauert und entfernt den Schutz. Diese Aktion gehört nicht in eine allgemeine Kopieranleitung. Auf einem eigenen Gerät unter **Systemsteuerung → BitLocker-Laufwerkverschlüsselung** das richtige Laufwerk auswählen, erst den Wiederherstellungsschlüssel und das Backup verifizieren und dann bewusst entschlüsseln.

## 6. Microsoft Defender Status

```powershell
# Defender-Status und letzter Scan
Get-MpComputerStatus

# Aktuelle Defender-Konfiguration
Get-MpPreference
```
