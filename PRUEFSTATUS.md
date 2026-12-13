# Prüfstatus der Anleitungen

Stand: 13. Dezember 2026.

## Automatisch geprüft

- Alle 106 Markdown-Dateien: interne Dateilinks und geschlossene Codeblöcke mit `python3 scripts/check_docs.py`. Der Check läuft bei Push und Pull Request in GitHub Actions.
- Markdown-Format: bestehender markdownlint-Workflow.
- Linux-Toolkit: Shell-Syntaxprüfung und `toolkit/tests/linux/test-ssh-config.sh` lokal erfolgreich.
- Windows-Installationsbeispiele: die sieben Paket-IDs für Chrome, Firefox, Bitwarden, VLC, 7-Zip, LibreOffice und PowerToys wurden gegen die Paketpfade im offiziellen `microsoft/winget-pkgs`-Repository geprüft.

## Auf echter Hardware noch zu prüfen

- Die Windows-Befehle und die PowerShell-Toolkit-Skripte konnten hier nicht unter Windows 11 ausgeführt werden. Die Dokumentation stützt sich auf die Microsoft-Befehlsdokumentation und eine statische Prüfung. Wer einen anderen Windows-Build oder einen verwalteten Firmenrechner nutzt, muss die angezeigten Rückfragen und Richtlinien vor Ort prüfen.
- Gerätespezifische Befehle in Datenrettung, Proxmox, BitLocker, Boot-Reparatur und Firewall können nicht allgemein auf jedem Rechner funktionieren. Quelle, Ziel, Gerätename, Backup und Zugriffsweg müssen vor dem Ausführen konkret geprüft werden. Diese Kapitel sind für gezielte Administration, nicht für den allgemeinen Neuinstallationsablauf.

## Regel für Support-Anleitungen

Ein kopierbarer Block enthält eine klar benannte Aktion. Erst die Auswirkungen lesen, dann nur den passenden Block ausführen. Beispiel-Apps sind Wahlmöglichkeiten und keine Sammelinstallation. Änderungen an Datenträgern, Verschlüsselung, Benutzerrechten oder Firewall sind ohne konkrete Geräteprüfung keine Einsteigerbefehle.

[Einfacher Windows-Start](01_Windows_11/README.md) · [Programme als einzelne Beispiele](01_Windows_11/02_Standardsoftware_Deployment.md)
