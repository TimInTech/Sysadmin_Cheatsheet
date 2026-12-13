# 04 Netzwerk und Reset (Windows 11)

Befehle für die Diagnose und Reparatur der Netzwerk-Infrastruktur unter Windows 11. Diese Befehle helfen oft bei undefinierbaren Verbindungsproblemen, WLAN-Abbrüchen oder IP-Konflikten.

## 1. Netzwerk prüfen und gezielt reparieren

**Jeden Block einzeln ausführen.** Für normales Aktualisieren von Windows sind diese Befehle nicht erforderlich.

### DNS-Cache leeren

Wenn Webseiten trotz bestehender Verbindung nicht erreichbar sind, zuerst diesen harmlosen Schritt in **PowerShell** versuchen:

```powershell
ipconfig /flushdns
```

### Netzwerk-Stack zurücksetzen

Nur wenn die einfache Prüfung nicht hilft. **PowerShell als Administrator** öffnen, den folgenden Block ausführen und danach Windows neu starten. VPN- oder Netzwerkeinstellungen können anschließend eine neue Einrichtung erfordern.

```powershell
netsh winsock reset
netsh int ip reset
```

`ipconfig /release` und `ipconfig /renew` unterbrechen die aktuelle Netzwerkverbindung und sind nur bei einer konkreten DHCP-Störung sinnvoll. Sie gehören nicht zum allgemeinen Reset.

## 2. WLAN / Wi-Fi Diagnose

Gespeicherte WLAN-Profile anzeigen:

```powershell
netsh wlan show profiles
```

WLAN-Bericht erzeugen:

```powershell
netsh wlan show wlanreport
```

Für ein bestimmtes Profil den Namen aus der vorherigen Ausgabe verwenden. Die Zeile mit einem erfundenen WLAN-Namen ist bewusst kein Kopierbefehl.

Klartext-Passwörter nicht in Befehlen dokumentieren oder unnötig ausgeben.

## 3. Firewall zurücksetzen

Falls ein Programm durch falsche Firewall-Regeln blockiert wird:

> **Warnung:** `netsh advfirewall reset` entfernt angepasste Firewall-Regeln. Vorher Regeln exportieren oder dokumentieren, besonders auf Remote-Systemen.

**Nur für gezielte Reparaturen.** Ein Reset löscht bestehende Firewall-Regeln und kann VPN, Freigaben oder Remotezugriff unterbrechen. Vorher sichern und nur am Gerät selbst ausführen.

Sicherung auf dem Desktop erstellen (**PowerShell als Administrator**):

```powershell
netsh advfirewall export "$env:USERPROFILE\Desktop\firewall-backup.wfw"
```

Erst nach Prüfung der Sicherungsdatei zurücksetzen:

```powershell
netsh advfirewall reset
```

Falls der Reset rückgängig gemacht werden muss:

```powershell
netsh advfirewall import "$env:USERPROFILE\Desktop\firewall-backup.wfw"
```

