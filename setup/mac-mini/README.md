# Einen Mac mini als Arbeitsplatz für einen Remote-Mitarbeiter einrichten

Am Ende arbeitet dein Mitarbeiter von seinem Laptop aus auf dem Mini: per SSH, per T3 mit einem Agenten und in angemeldeten Webportalen. Du behältst Gerät, Adminrechte und die Möglichkeit, den Zugang wiederherzustellen oder zu entziehen.

**Owner** ist die Person, der Gerät und Firmenkonten gehören. **Mitarbeiter** ist die Person, die damit arbeitet.

**Der Weg:** Vor Ort nur so viel, bis SSH vom Owner-Rechner aufs Adminkonto läuft. Den Rest richtet der Agent auf dem Owner-Rechner per SSH ein. Danach übernimmt der Mitarbeiter von seinem Laptop aus.

| Phase | Wer | Wo | Dauer |
|---|---|---|---|
| 1. Vor Ort bis SSH | Owner | am Mini | 20 Minuten |
| 2. Einrichtung per SSH | Agent des Owners | Owner-Rechner | 15 Minuten |
| 3. Übernahme | Mitarbeiter | eigener Laptop | 30 Minuten |
| 4. Übergabe | beide | Owner vor Ort | 10 Minuten |

## Bereitlegen

| Wer | Was |
|---|---|
| Owner | Mini mit Strom, Netzwerk, Bildschirm, Tastatur. 1Password, Tailscale-Verwaltung, ein Agent auf dem eigenen Rechner, der dort `op` und SSH nutzen darf. |
| Mitarbeiter | Laptop im Firmen-Tailnet, Firmen-E-Mail mit MFA, öffentlicher SSH-Schlüssel auf GitHub, Zugang zum Arbeits-Repo und zu Claude oder Codex. |
| Gemeinsam | Gerätename (Schema `scalable-mini-NN`), Arbeits-Repo, ein Webportal für den Abschlusstest. |

**Auftrag an den Agenten des Owners:**

> Führe mich durch `setup/mac-mini/README.md`. Am Mini sag mir pro Schritt genau, was ich wo klicke, ohne Erklärungen. Sobald SSH läuft, machst du alles Weitere selbst per SSH. Passwörter liest du aus 1Password und gibst sie nie aus.

## 1. Vor Ort bis SSH (Owner am Mini)

Die Reihenfolge ist fest: **1Password, Tailscale, SSH.** Ohne 1Password fehlen dir am Mini alle Zugänge.

1. **Adminpasswort zuerst in 1Password.** Der Agent legt auf dem Owner-Rechner den Eintrag `<gerätename>: <Owner>` im Owner-Tresor an. Du tippst das Passwort im Einrichtungsassistenten ab. Setzt du ein anderes, trägst du es sofort im Eintrag nach.
2. **Einrichtungsassistent:** lokales Administratorkonto, Accountname wie auf deinen anderen Macs. Apple Account überspringen.
3. **1Password:** In Safari bei 1Password im Web anmelden. Alle weiteren Zugänge kommen aus diesem Tab. [1Password im Browser](https://support.1password.com/getting-started-browser/)
4. **Tailscale:** Die App von `tailscale.com/download/mac` installieren, nur als Brücke bis SSH. In Phase 2 ersetzt der Agent sie durch den Systemdienst. Mit **demselben Konto wie auf dem Owner-Rechner** anmelden, sonst landet der Mini in einem anderen Tailnet. Verlangt das Tailnet eine Geräte-Freigabe, den Mini in der Tailscale-Verwaltung bestätigen. [Tailscale für Mac](https://tailscale.com/kb/1016/install-mac)
5. **Freigaben:** Unter **Systemeinstellungen → Allgemein → Freigaben** die **Entfernte Anmeldung** und die **Bildschirmfreigabe** einschalten. **Entfernte Verwaltung** bleibt aus.
6. **Agent sagen: „SSH ist an“.** Er meldet sich einmal mit dem Adminpasswort aus 1Password an, hinterlegt deinen öffentlichen Schlüssel und prüft `ssh <admin>@<tailscale-ip> 'whoami && hostname'` ohne Passwort. Abtippen musst du nichts.

**Bestanden:** SSH vom Owner-Rechner aufs Adminkonto klappt ohne Passwort.

Diese drei Dinge brauchen den Bildschirm. Erledige sie, solange du vor Ort bist:

7. **FileVault:** **Datenschutz & Sicherheit → FileVault → Einschalten**, „Wiederherstellungsschlüssel erstellen“ wählen, nicht iCloud. Den Schlüssel sofort als Feld `FileVault` in den Admin-Eintrag in 1Password eintragen. [Apple FileVault](https://support.apple.com/en-gb/guide/mac-help/mh11785/mac)
8. **Wo ist?:** Unter **Systemeinstellungen → Anmelden** mit einem Apple Account auf Firmenadresse anmelden. Unter iCloud alles aus außer **„Wo ist mein Mac?“**. Login als `Apple [Firma]` im Owner-Tresor.
9. **Mitarbeiterkonto:** **Benutzer & Gruppen → Benutzer hinzufügen**, Typ **Standard**, Accountname `vornamenachname`, vorläufiges Passwort. „Diesen Computer verwalten“ bleibt aus.

## 2. Einrichtung per SSH (Agent des Owners)

Alles per `ssh <admin>@<tailscale-ip>`. `sudo` bekommt das Adminpasswort per Pipe direkt aus 1Password (`op read … | ssh … 'sudo -S -p "" …'`). Der Wert erscheint nie im Terminal.

| Schritt | Befehl auf dem Mini (mit `sudo`, wo nötig) |
|---|---|
| SSH-Alias auf dem Owner-Rechner | Eintrag in `~/.ssh/config` mit Tailscale-IP und 1Password-SSH-Agent |
| Gerätename | `scutil --set ComputerName/LocalHostName/HostName <gerätename>` |
| Command Line Tools | `softwareupdate -l`, dann `softwareupdate -i "Command Line Tools for Xcode …" --agree-to-license` |
| Homebrew | `/opt/homebrew` anlegen und dem Admin übergeben, dann `git clone https://github.com/Homebrew/brew /opt/homebrew`. Der offizielle Installer braucht ein Terminal am Mini für `sudo` |
| Pfad | `eval "$(/opt/homebrew/bin/brew shellenv)"` in `~/.zprofile` |
| Werkzeuge | `brew install gh jq ripgrep python gnupg dopplerhq/cli/doppler` und `brew install --cask 1password 1password-cli` |
| Dauerbetrieb | `pmset -a sleep 0 disksleep 0 displaysleep 10 autorestart 1 womp 1` |
| Tailscale als Systemdienst | `brew install tailscale`. Dann per `nohup`-Skript als root: App beenden und nach `~/.Trash` verschieben, `tailscaled install-system-daemon`, `tailscale up --hostname=<gerätename>`, Login-URL per `launchctl asuser … open -a Safari` am Mini öffnen. Der Owner meldet sich dort einmal an. Grund: Die App läuft erst nach einer Anmeldung, der Dienst schon am Anmeldefenster. Danach in der Tailscale-Verwaltung den alten Eintrag entfernen und den neuen auf `<gerätename>` umbenennen, `~/.ssh/config` auf die neue IP stellen |
| Updates | `defaults write /Library/Preferences/com.apple.SoftwareUpdate AutomaticallyInstallMacOSUpdates -bool false`. Laden bleibt an, installiert wird von Hand mit `authrestart`. Ein Update-Neustart bleibt sonst am FileVault-Bildschirm hängen |
| Neustart-Test | `fdesetup authrestart -inputplist` (Benutzer und Passwort als Plist über stdin, `sudo` davor). Bestanden, wenn SSH ohne angemeldeten Nutzer zurückkommt, rund 30 Sekunden |
| Aufräumen | GarageBand, iMovie, Keynote, Numbers, Pages und `/Library/Audio/Apple Loops` löschen. Systemapps liegen auf dem versiegelten Volume und bleiben |
| Mitarbeiter-SSH | `https://github.com/<login>.keys` nach `~<mitarbeiter>/.ssh/authorized_keys` (700/600, Besitzer Mitarbeiter). Konto zu `com.apple.access_ssh` und `com.apple.access_screensharing` hinzufügen |
| Mitarbeiter-Neustart | `fdesetup list` muss den Mitarbeiter zeigen, sonst `fdesetup add -usertoadd <mitarbeiter>`. Dann `<mitarbeiter> ALL=(root) /usr/bin/fdesetup authrestart` nach `/etc/sudoers.d/fdesetup-authrestart` (vorher `visudo -cf`, Rechte 0440). So startet er neu, ohne Admin zu sein |
| Tailnet-Regel | Zugriff des Mitarbeiters auf den Mini, TCP 22 und 5900, begrenzen. [Tailscale-Zugriffsregeln](https://tailscale.com/docs/features/access-control/grants/grants-explained) |

**Bestanden:** `command -v brew git gh jq rg python3 op doppler` liefert 8 Pfade. `/Applications` enthält nur 1Password und Safari. Nach `authrestart` kommt SSH ohne Anmeldung zurück.

## 3. Übernahme (Mitarbeiter am eigenen Laptop)

1. **SSH testen:** `ssh <mitarbeiter>@<gerätename> 'whoami && hostname'`. Den Host-Fingerabdruck beim ersten Mal mit dem Owner abgleichen.
2. **Grafisch anmelden:** Im Finder **Gehe zu → Mit Server verbinden**, `vnc://<gerätename>`, mit dem eigenen Konto anmelden. Vorläufiges Passwort unter **Benutzer & Gruppen** ändern.
3. **Pfad:** `echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile`, neues Terminal, `command -v brew gh op doppler`.
4. **Zugänge**, einmal einrichten:

| Zugang | Einrichten | Bestanden |
|---|---|---|
| 1Password | App öffnen, anmelden, unter **Einstellungen → Entwickler** die CLI-Integration einschalten | `op vault list` zeigt nur die freigegebenen Tresore |
| GitHub | `gh auth login`, dann `gh auth setup-git` | `gh api user --jq .login` nennt den eigenen Login |
| Repo | `git clone` nach `~/Code/<repo>` | `git status` im Ordner läuft |
| Büro-VPN | WireGuard aus dem App Store, das eigene Dokument aus dem gemeinsamen Tresor laden, **Tunnel aus Datei importieren** | Über den Handy-Hotspot Tunnel an, `ssh <mitarbeiter>@<lan-ip>` |
| Doppler | Im Repo-Ordner `doppler login --scope "$PWD" --no-copy`, dann `doppler setup` | `doppler run --no-fallback -- /usr/bin/true && echo ok` |

5. **T3:** T3-CLI nach Anleitung installieren, `t3 up --connect --no-lan`, `t3 status`. **Require approval for new devices** einschalten. Der Owner bestätigt den Laptop. Unter **Settings → Providers** Claude oder Codex für den Mini anmelden. Findet T3 den Agenten nicht, den Pfad aus `command -v claude` unter **Binary path** eintragen. [T3 installieren](https://t3.codes/docs/install) · [T3-Fernzugriff](https://t3.codes/docs/remote-access)
6. **Browser:** Aside im Konto installieren, ein Arbeitsprofil anlegen und beim vereinbarten Portal anmelden. Patchright mit eigenem Chromium in `~/.venvs/patchright` installieren. [Aside](https://docs.aside.com/help/get-started.md) · [Patchright](https://github.com/Kaliiiiiiiiii-Vinyzu/patchright-python)

**Bestanden:** Ein neuer T3-Thread vom Laptop beantwortet „Führe `whoami`, `hostname` und `git status --short --branch` aus“ mit Mitarbeiterkonto, Mini und richtigem Branch. Der Agent liest über Aside den Workspace-Namen im Portal ab.

## 4. Übergabe (Owner vor Ort)

1. **Neustart:** Owner startet den Mini neu und entsperrt FileVault, am Mini oder per SSH aus dem LAN (siehe unten). Der Mitarbeiter meldet sich per Bildschirmfreigabe an und sperrt den Bildschirm.
2. **Test vom Laptop über den Handy-Hotspot:** SSH, ein neuer T3-Thread, der Aside-Lesetest. Läuft T3 nicht von selbst, das Anmeldeobjekt prüfen und den Neustart wiederholen.
3. **Protokoll** in der Notiz des Admin-Eintrags in 1Password: Gerätename, Tailscale-IP, Mitarbeiterkonto, wer vor Ort entsperrt, Datum, Testergebnisse.

**Nach einem Stromausfall** startet der Mini von selbst und wartet am FileVault-Bildschirm. Tailscale läuft dann noch nicht, aber SSH im LAN schon: `ssh <admin>@<lan-ip>` mit Passwort statt Schlüssel meldet „This system is locked“ und entsperrt mit dem Adminpasswort aus 1Password („System successfully unlocked“). Nach rund einer Minute ist der Mini wieder im Tailnet. Dafür muss der Mini per LAN-Kabel am Router hängen und der entsperrende Rechner im Büronetz sein, vor Ort oder über das Büro-VPN (nächster Abschnitt). Eine USV zwischen Steckdose und Mini fängt kurze Ausfälle ganz ab.

**Neustarts nur mit `sudo fdesetup authrestart`,** auch durch den Mitarbeiter. Dann ist der Mini nach 30 Sekunden wieder erreichbar. Ein normaler Neustart über das Apple-Menü sperrt alle aus, bis jemand aus dem Büronetz entsperrt.

## Büro-VPN zum Entsperren (Owner, einmal pro Standort)

Tailscale hilft am FileVault-Bildschirm nicht, es startet erst nach dem Entsperren. Der Router läuft immer. Mit WireGuard auf dem Router kommen Owner und Mitarbeiter von überall ins Büronetz und entsperren per SSH. Schritte für eine FritzBox:

1. **Eigenes Subnetz:** **Heimnetz → Netzwerk → Netzwerkeinstellungen → IPv4**, Adresse z. B. `192.168.42.1`. Grund: `192.168.178.x` ist der FritzBox-Standard und kollidiert mit dem Heimnetz am anderen Ende des Tunnels. Danach am Mini das LAN-Kabel kurz ziehen, sonst behält er bis zu 5 Tage die alte Adresse und ist offline.
2. **Feste Adresse für den Mini:** **Heimnetz → Netzwerk →** Mini → „Diesem Netzwerkgerät immer die gleiche IPv4-Adresse zuweisen“.
3. **MyFRITZ!:** **Internet → MyFRITZ!-Konto**, Owner-Adresse eintragen, Bestätigungslink aus der Mail öffnen. HTTPS-Internetzugriff und Direktverbindung bleiben aus. Der Agent prüft, dass `dig +short A <adresse>.myfritz.net` die öffentliche IP des Büros liefert. Liefert es nichts, ist der Anschluss DS-Lite und das VPN geht nur über IPv6.
4. **Ein Zugang pro Person:** **Internet → Freigaben → VPN (WireGuard) → Verbindung hinzufügen → Einzelgerät verbinden**, Name wie `<owner>-<rechner>` oder `<mitarbeiter>`, Taste an der Box drücken, **Einstellungen herunterladen**. Den QR-Code nicht abfotografieren, er enthält den privaten Schlüssel.
5. **Agent baut die Dateien um:** `AllowedIPs` auf das Büronetz (`192.168.42.0/24`), `DNS`-Zeilen raus. Sonst läuft der gesamte Verkehr übers Büro und stört Tailscale. Ablage als 1Password-Dokument: Owner-Zugang im Owner-Tresor, Mitarbeiter-Zugang in einem eigenen Tresor nur für Owner und Mitarbeiter (Mitarbeiter: Lesen). Originale aus `~/Downloads` löschen.
6. **Owner-Rechner:** WireGuard aus dem App Store, **Tunnel aus Datei importieren**. SSH-Alias `<gerätename>-lan` auf die LAN-Adresse des Minis.

**Bestanden:** Über den Handy-Hotspot Tunnel an, `ssh <gerätename>-lan` kommt durch. Aus dem Büronetz selbst klappt der Test nicht, dort bekommt der Tunnel keine Antwort.

## Wenn etwas ausfällt

| Symptom | Zuerst prüfen |
|---|---|
| Weder SSH noch T3 | Mini hängt vermutlich am FileVault-Bildschirm: Büro-VPN an, `ssh <admin>@<lan-ip>` mit Passwort entsperrt. Antwortet er auch im Büronetz nicht: vor Ort Strom und Netzwerkkabel prüfen |
| SSH geht, T3 nicht | `t3 service status` im Mitarbeiterkonto |
| T3 geht, SSH nicht | `tailscale status` am Mini (Systemdienst `com.tailscale.tailscaled`), Tailnet-Regel für Port 22, `authorized_keys` |
| Nur das Portal nicht | Aside-Arbeitsprofil öffnen, Sitzung erneuern |

## Mitarbeiterwechsel

1. Arbeitsdateien sichern, die liegen ohnehin im Repo oder Team-Drive.
2. Zugriffe entziehen: T3-Geräte und Sitzungen, Tailnet, WireGuard-Zugang auf dem Router, Repo, Provider, 1Password-Tresore, Doppler-Projekt. Verlässt die Person die Firma, auch den Doppler-Workplace.
3. Auf dem Mini per SSH: Mitarbeiterkonto sperren, `authorized_keys` leeren, aus `com.apple.access_ssh` und `com.apple.access_screensharing` entfernen, `/etc/sudoers.d/fdesetup-authrestart` löschen, `fdesetup remove -user <mitarbeiter>`.
4. Gemeinsam genutzte Passwörter wechseln, Portal-Sitzungen widerrufen. Prüfen, dass das alte Gerät keinen Zugriff mehr hat.
