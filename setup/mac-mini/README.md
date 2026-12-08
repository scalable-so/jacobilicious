# Einen Mac mini als Arbeitsplatz für einen Remote-Mitarbeiter einrichten

Am Ende kann dein Mitarbeiter von seinem Laptop aus einen Agenten starten, im Firmen-Repo arbeiten und ein angemeldetes Webportal bedienen. Du behältst den Mac, die Adminrechte und die Möglichkeit, den Zugang wiederherzustellen oder zu entziehen.

Die Anleitung ist für einen Mac mini mit Apple Silicon im Büro geschrieben. **Owner** ist die Person, der das Gerät und die Firmenkonten gehören. **Mitarbeiter** ist die Person, die damit arbeitet. Beim eigenen Mac kannst du beide Rollen übernehmen.

## 1. Alles für den ersten Durchlauf bereitlegen

| Wer | Was bereitliegen muss |
|---|---|
| Owner vor Ort | Mac mit Strom, Netzwerk, Bildschirm und Tastatur. Zugriff auf Firmen-Passwortmanager, Tailscale-Verwaltung und die Wiederherstellungsadresse für das T3-Konto. |
| Mitarbeiter | Eigener Laptop, Firmen-E-Mail mit MFA, Zugang zum Arbeits-Repo und zu einem Agenten-Anbieter wie Claude oder Codex. |
| Gemeinsam | Einen Namen für den Mac, ein freigegebenes Repo und ein Webportal für den Abschlusstest festlegen. Ein Smartphone mit Hotspot bereithalten. |

**Wenn du einen Agenten durch die Einrichtung führen lässt, gib ihm diesen Auftrag:**

> Führe mich auf dem neuen Mac durch diese Anleitung. Prüfe zuerst Gerätenamen, macOS-Version, Benutzerkonto und vorhandene Programme. Überspringe bestandene Schritte. Führe die technischen Prüfungen selbst aus. Bei Login, MFA, Adminfreigabe oder Neustart sag mir genau, was ich auf welchem Gerät tun soll. Zugangsdaten gebe ich direkt in der jeweiligen App ein. Halte pro Schritt das beobachtete Ergebnis fest. Wenn etwas scheitert, nenne den ersten fehlgeschlagenen Test und setze dort wieder an.

## 2. Owner-Zugang zuerst, dann Eigentum und Arbeitskonto trennen

**Ziel: so schnell wie möglich SSH vom eigenen Rechner aufs Adminkonto.** Danach richtet der Agent den Rest selbst ein und räumt auf. Am Mini tippst du nur, was ohne SSH nicht geht. Die Reihenfolge ist fest: **1Password, dann Tailscale, dann SSH.** Ohne 1Password fehlen dir am Mini alle Zugänge.

1. **Owner:** Lege das Adminpasswort zuerst auf deinem eigenen Gerät in 1Password an. Richte dann den Mac mit diesem lokalen Administratorkonto ein. Überspringe den privaten Apple Account im Einrichtungsassistenten. Für „Wo ist?“ und die Aktivierungssperre meldest du dich später mit einem Apple Account auf Firmenadresse an und schaltest iCloud-Sync bis auf „Wo ist mein Mac?“ aus.
2. **Owner, 1Password:** Öffne am Mini **Safari** und melde dich bei 1Password im Web an. Ab jetzt kommen alle Passwörter, Logins und Schlüssel aus diesem Tab. Nichts aus dem Gedächtnis eintippen. [1Password im Browser](https://support.1password.com/getting-started-browser/)
3. **Owner, Tailscale:** Lade Tailscale von `tailscale.com/download/mac`, installiere es und melde dich mit **demselben Konto an wie auf deinem eigenen Rechner**. Ein anderes Konto landet in einem anderen Tailnet. Verlangt das Tailnet eine Geräte-Freigabe, bestätige den Mini in der Tailscale-Verwaltung. [Tailscale installieren](https://tailscale.com/kb/1016/install-mac)
4. **Owner, SSH:** Aktiviere unter **Systemeinstellungen → Allgemein → Freigaben** die **Entfernte Anmeldung** und die **Bildschirmfreigabe**, beide zunächst nur für das Adminkonto. **Entfernte Verwaltung** bleibt aus. Den öffentlichen SSH-Schlüssel tippst du nicht ab: Der Agent auf deinem Rechner meldet sich einmal mit dem Adminpasswort aus 1Password per SSH an und schreibt den Schlüssel nach `~/.ssh/authorized_keys`. Prüfe danach `ssh ADMINNUTZER@TAILSCALE-NAME 'whoami && hostname'` ohne Passwort. [Apple-Fernanmeldung](https://support.apple.com/guide/mac-help/allow-a-remote-computer-to-access-your-mac-mchlp1066/mac)

   Ab hier läuft alles per SSH. Der Agent setzt Computernamen, installiert Command Line Tools, Homebrew und Werkzeuge (siehe unten) und reicht `sudo` das Adminpasswort direkt aus 1Password weiter. Den Homebrew-Installer ersetzt er durch einen `git clone` nach `/opt/homebrew`, weil der Installer ohne Terminal am Mini kein `sudo` bekommt.
5. **Owner:** Lege unter **Systemeinstellungen → Benutzer & Gruppen** ein persönliches **Standardkonto** für den Mitarbeiter an.
6. **Owner:** Aktiviere unter **Datenschutz & Sicherheit → FileVault** die Verschlüsselung mit Wiederherstellungsschlüssel. Hinterlege ihn in einem Owner-Tresor, den du auch von einem zweiten Gerät erreichst. Bestimme, wer nach einem Neustart vor Ort entsperren kann. [Apple FileVault](https://support.apple.com/en-gb/guide/mac-help/mh11785/mac)
7. **Mitarbeiter:** Melde dich im Standardkonto an. Richte dort die persönlichen Firmenzugänge ein. Gemeinsame Portal-Logins kommen in einen eigenen Arbeitstresor. Wiederherstellung für Admin, T3 und Passwortmanager bleibt beim Owner. [1Password-Tresore verwalten](https://support.1password.com/create-share-vaults-teams/)

**Bestanden:** Der Owner erreicht das Adminkonto per SSH über Tailscale. Der Mitarbeiter kann das vereinbarte Portal öffnen. Der Owner findet von seinem zweiten Gerät den FileVault-Eintrag. Der Mitarbeiter sieht nur die für ihn freigegebenen Tresore.

### Werkzeuge im Arbeitskonto einrichten

**Owner, einmalig.** Installiere Apples Command Line Tools mit `xcode-select --install`, falls `xcode-select -p` keinen Pfad meldet. Installiere Homebrew im Adminkonto nach der offiziellen Anleitung. Der Owner pflegt die gemeinsame Installation. Führe die folgenden Befehle in seinem Terminal aus. [Homebrew-Installation](https://docs.brew.sh/Installation)

```bash
brew install gh jq ripgrep python gnupg
brew install --cask 1password 1password-cli
brew install dopplerhq/cli/doppler
```

**Mitarbeiter, im Standardkonto.** Ergänze einmal `eval "$(/opt/homebrew/bin/brew shellenv)"` in `~/.zprofile` und öffne ein neues Terminal. Prüfe mit `command -v brew git gh jq rg python3 op doppler`, ob alle acht Befehle einen Pfad liefern. Git und `gh` brauchst du fürs Repo, `rg` und `jq` für die Suche in Dateien und JSON, Python für Patchright und GnuPG für Dopplers Signaturprüfung. [Doppler-Installation](https://docs.doppler.com/docs/install-cli)

| Zugang | Einmal einrichten | Bestanden |
|---|---|---|
| GitHub | `gh auth login` mit dem Firmenzugang abschließen. Für einen HTTPS-Clone anschließend `gh auth setup-git` ausführen. | `gh api user --jq .login` nennt den richtigen Nutzer. `gh repo view ORG/REPO --json nameWithOwner` findet das vereinbarte Repo. |
| 1Password | Im Arbeitskonto die Desktop-App öffnen und unter **Einstellungen → Entwickler** die Integration mit der 1Password CLI aktivieren. Der Mitarbeiter bestätigt die Systemabfrage. | `op vault get "Arbeitstresor" >/dev/null && echo "Tresor erreichbar"` meldet Erfolg. Ersetze `Arbeitstresor` durch den freigegebenen Namen. [1Password CLI](https://developer.1password.com/docs/cli/get-started/) |
| Doppler | Sobald das Arbeits-Repo geklont ist, in dessen Ordner wechseln. `doppler login --scope "$PWD" --no-copy` ausführen, dann mit `doppler setup` das freigegebene Projekt und die Entwicklungskonfiguration auswählen. | `doppler run --no-fallback -- /usr/bin/true && echo "Doppler erreichbar"` bestätigt den aktuellen Zugriff, ohne Secret-Werte auszugeben. [Doppler CLI](https://docs.doppler.com/docs/install-cli) |

Wiederhole den Pfad- und Zugriffstest im ersten **T3-Terminal auf dem Mini**. So erkennst du, ob die Programme auch für den Agenten erreichbar sind. Einen Service-Account richtest du erst ein, wenn ein konkreter Hintergrundjob ohne anwesenden Menschen laufen soll.

## 3. T3 Connect für die tägliche Arbeit einrichten

1. **Im Standardkonto des Mac mini:** Installiere die T3-CLI nach Herstelleranleitung. Für diesen Dauerläufer übernimmt der CLI-Hintergrunddienst den Betrieb. Ein bereits als Desktop-Host eingerichteter Mac nutzt die T3-App als Server. Pro Arbeitskonto genau einen dieser Betriebswege verwenden. [T3 installieren](https://t3.codes/docs/install)
2. Verwende ein firmenkontrolliertes T3-Konto für diesen Arbeitsplatz. Angemeldete Geräte sehen alle Hosts dieses Kontos. **Beim CLI-Dauerläufer** führst du im Terminal des Minis `t3 up --connect --no-lan` aus und prüfst die Verbindung mit `t3 status`. **Bei einem bereits eingerichteten Desktop-Host** aktivierst du T3 Connect in der laufenden App unter **Settings → Sharing & access**. Aktiviere für den gewählten Host **Require approval for new devices**, bevor du den Mitarbeiter-Laptop verbindest. [T3-Fernzugriff](https://t3.codes/docs/remote-access)
3. **Am Laptop des Mitarbeiters:** Melde dich bei T3 Connect an. Der Owner bestätigt das neue Gerät. Wähle den Mini aus und richte unter **Settings → Providers** Claude oder Codex für **diesen Mini** ein. Der Mitarbeiter schließt den Anbieter-Login ab. [T3 und Agenten-Anbieter](https://t3.codes/docs/install)
4. Klone das freigegebene Repo im Standardkonto unter `~/Code/` und öffne es auf dem Mini als T3-Projekt. Starte vom Laptop einen Thread mit diesem Auftrag: **„Führe `whoami`, `hostname` und `git status --short --branch` aus. Lies die README und sag mir in einem Satz, wozu das Repo dient.“**

**Bestanden:** Die Antwort nennt den Arbeitsnutzer, den Mini und den richtigen Branch. Falls T3 den lokal installierten Agenten nicht findet, ermittle im Arbeitskonto mit `command -v claude` oder `command -v codex` den Pfad und trage ihn beim Provider unter **Binary path** ein. [T3-Installation und Provider-Pfade](https://t3.codes/docs/install)

## 4. SSH als unabhängigen zweiten Zugang testen

1. **Owner:** Der Mini ist seit Schritt 2 im Firmen-Tailnet. Verbinde jetzt den Mitarbeiter-Laptop. Begrenze die Tailscale-Freigabe für diesen Zugang auf den vorgesehenen Nutzer, den Mini und TCP-Port 22. Prüfe bestehende breitere Freigaben mit. Stelle den Mini in ein Büronetz, aus dem er ausschließlich die für seine Arbeit vorgesehenen Systeme erreicht. [Tailscale-Zugriffsregeln](https://tailscale.com/docs/features/access-control/grants/grants-explained)
2. Die Entfernte Anmeldung läuft seit Schritt 2. Füge unter **Systemeinstellungen → Allgemein → Freigaben → Entfernte Anmeldung → Nur diese Benutzer** das Arbeitskonto hinzu. Hinterlege dessen öffentlichen SSH-Schlüssel im Arbeitskonto unter `~/.ssh/authorized_keys`. Der private Schlüssel bleibt beim Mitarbeiter. [Apple-Fernanmeldung](https://support.apple.com/guide/mac-help/allow-a-remote-computer-to-access-your-mac-mchlp1066/mac)
3. **Mitarbeiter:** Wechsle am Laptop auf den Handy-Hotspot. Verbinde Tailscale. Ersetze in diesem Befehl `ARBEITSNUTZER` und `TAILSCALE-NAME` durch eure Werte. Vergleiche beim ersten Verbinden den angezeigten Host-Fingerabdruck mit dem Mini.

   ```bash
   ssh -o PasswordAuthentication=no -o KbdInteractiveAuthentication=no \
     ARBEITSNUTZER@TAILSCALE-NAME 'whoami && hostname'
   ```

**Bestanden:** Über den Hotspot erscheinen Arbeitsnutzer und Gerätename. Der Zugang funktioniert auch bei geschlossenem T3-Fenster auf dem Laptop. Dafür braucht der Router keine Portweiterleitung.

## 5. Browser so einrichten, dass der Agent wirklich arbeiten kann

| Aufgabe | Einrichtung | Funktionstest |
|---|---|---|
| **Eine Seite gemeinsam mit dem Agenten ansehen** | Öffne den eingebauten Browser im T3-Projekt. Beim ersten Start lädt T3 den Browser für den Host. | Lass den Agenten `example.com` öffnen und die sichtbare Überschrift nennen. Du siehst dieselbe Seite im Projekt. [T3-Browser](https://t3.codes/docs/remote-access) |
| **In einem angemeldeten Portal arbeiten** | Installiere **Aside** im Arbeitskonto. Lege ein reines Arbeitsprofil an und melde dich darin beim vereinbarten Portal an. Installiere die CLI unter **Settings → Developers**. Öffne ein neues Terminal und führe `aside guide` aus. | Lass den T3-Agenten über die lokale Aside-CLI im Arbeitsprofil den Namen des angemeldeten Firmen-Workspaces ablesen. Vergleiche ihn mit der Anzeige im Portal. [Aside einrichten](https://docs.aside.com/help/get-started.md) · [Aside-CLI](https://docs.aside.com/help/developers.md) |
| **Einen wiederholbaren Browserablauf ausführen** | Installiere **Patchright** mit eigenem Chromium in einer Python-Umgebung des Arbeitsnutzers. Dafür brauchst du keine Portal-Cookies. | Führe den folgenden Test aus einem T3-Terminal auf dem Mini aus. Er öffnet Chromium, klickt einen Button und prüft das Ergebnis. [Patchright für Python](https://github.com/Kaliiiiiiiiii-Vinyzu/patchright-python) |

**Patchright einrichten und testen** setzt ein aktuelles `python3` voraus. Fehlt es, installiere zuerst Python 3 für macOS. [Python für macOS](https://www.python.org/downloads/macos/)

```bash
python3 -m venv "$HOME/.venvs/patchright"
"$HOME/.venvs/patchright/bin/python" -m pip install patchright
"$HOME/.venvs/patchright/bin/patchright" install chromium

"$HOME/.venvs/patchright/bin/python" - <<'PY'
from patchright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.set_content("""
        <button>Test starten</button><output></output>
        <script>
          document.querySelector("button").onclick = () =>
            document.querySelector("output").textContent = "OK";
        </script>
    """)
    page.get_by_role("button", name="Test starten").click()
    assert page.locator("output").inner_text() == "OK"
    browser.close()
    print("Patchright OK")
PY
```

**Bestanden:** Der Mitarbeiter sieht den T3-Browsertab, Aside erkennt den richtigen Firmen-Workspace und das Terminal meldet `Patchright OK`. Die drei Tests decken unterschiedliche Fehler ab. Ein grüner Chromium-Test sagt noch nichts über den Portal-Login aus.

## 6. Autostart, Berechtigungen und Sicherung einmal richtig setzen

| Einstellung | Was du setzt | Woran du erkennst, dass es funktioniert |
|---|---|---|
| **Strom und Ruhezustand** | Unter **Energie** automatischen Ruhezustand bei ausgeschaltetem Display verhindern. Beim Mac mini den Start nach Stromausfall aktivieren, sofern angeboten. | Sperre den Bildschirm. Starte vom Laptop einen neuen T3-Auftrag. [Mac mini als Server](https://support.apple.com/en-euro/guide/mac-mini/apd05a94454f/mac) |
| **Start bei Anmeldung** | Beim CLI-Host startet der T3-Benutzerdienst mit der Anmeldung im Arbeitskonto. Beim Desktop-Host fügt der Mitarbeiter die T3-App zu seinen Anmeldeobjekten hinzu. Tailscale und, wenn täglich gebraucht, Aside unter **Allgemein → Anmeldeobjekte & Erweiterungen** prüfen. Das Arbeitskonto nach der Arbeit sperren. | Nach der nächsten lokalen Anmeldung funktionieren T3, SSH und der Aside-Lesetest wieder. [T3-Hintergrunddienst](https://t3.codes/docs/background-service) · [Tailscale nach Neustart](https://tailscale.com/docs/how-to/run-unattended) |
| **Agentenrechte** | Starte mit dem Arbeits-Repo als freigegebenem Ordner und mit Rückfrage für Aktionen außerhalb. Erteile zusätzliche macOS-Rechte erst für eine konkrete Funktion. | Der Agent kann eine Testdatei im Arbeits-Repo anlegen. Eine benötigte Freigabe lässt sich der richtigen App und Aktion zuordnen. |
| **Git-Hooks** | Falls das Repo Hooks mitliefert, führe dessen dokumentierten Setup-Befehl im Arbeitskonto aus. Prüfe den vorgesehenen Hook an einer harmlosen Teständerung auf einem lokalen Testbranch. | Der konfigurierte Check läuft beim vorgesehenen Git-Befehl und meldet das erwartete Ergebnis. Ein frischer Clone allein belegt das nicht. |
| **Sicherung** | Arbeitsdateien gehören ins Firmen-Repo oder Team-Drive. Richte für lokale Einzelstücke ein verschlüsseltes Backup ein. | Öffne eine Repo-Datei auf einem zweiten Gerät. Stelle eine lokale Testdatei aus dem Backup unter einem anderen Namen wieder her. [Apple Time Machine](https://support.apple.com/en-us/104984) |

## 7. Übergabe mit echtem Neustart

Plane den Neustart, solange der Owner vor Ort ist. Prüfe nach der Anmeldung im Arbeitskonto den gewählten T3-Host. Beim CLI-Host zeigt `t3 service status` den laufenden Dienst. Beim Desktop-Host ist der Autostart bestanden, wenn sich nach der Anmeldung selbstständig ein T3-Fenster öffnet. Fehlt es, vermerke den Autostart als fehlgeschlagen. Für den sofortigen Zugriff kannst du T3 von Hand öffnen. Prüfe danach das Anmeldeobjekt und wiederhole den Neustarttest. Für einen Kaltstart mit FileVault muss jemand vor Ort entsperren können. [T3-Dienstverhalten](https://t3.codes/docs/background-service) · [Apple FileVault](https://support.apple.com/en-gb/guide/mac-help/mh11785/mac)

1. **Owner:** Starte den Mini neu, entsperre FileVault und stelle die Anmeldung im Arbeitskonto her. Sperre anschließend den Bildschirm.
2. **Mitarbeiter am Hotspot:** Verbinde dich per SSH. Starte danach über T3 einen **neuen** Thread im Arbeits-Repo. Wiederhole den Aside-Lesetest und den Patchright-Klicktest.
3. **Gemeinsam:** Haltet im privaten Übergabeprotokoll Gerätename, Arbeitsnutzer, Owner, Person für die Entsperrung vor Ort, Datum und Testergebnisse fest. Verweise für die Wiederherstellung auf den Tresoreintrag. Schlüssel und Passwörter bleiben im Tresor.

**Wenn etwas ausfällt:** Sind beide Fernzugänge weg, prüft vor Ort zuerst FileVault, Anmeldung, Strom und Netzwerk. Funktioniert nur SSH, prüft beim CLI-Host `t3 service status`. Beim Desktop-Host prüft ihr vor Ort, ob die T3-App im Arbeitskonto mit geöffnetem Fenster läuft. Funktioniert T3 allein, prüft Tailscale, die Freigabe für Port 22 und den SSH-Schlüssel. Funktioniert nur das Portal nicht, öffnet das gewählte Aside-Arbeitsprofil und erneuert dort die Sitzung.

**Bei Mitarbeiterwechsel:** Der Owner sichert die Arbeitsdateien, widerruft T3-Geräte und Sitzungen, entzieht Tailnet-, Repo-, Provider- und Tresorzugriff und entfernt den öffentlichen SSH-Schlüssel.

**Doppler:** Der Owner entzieht den Zugriff auf das Arbeitsprojekt. Verlässt der Mitarbeiter die Firma, entfernt der Owner ihn auch aus dem Doppler-Workplace. Prüfe im bisher verwendeten Arbeitskonto und Repo mit `doppler run --no-fallback -- /usr/bin/true`, dass Doppler den Zugriff verweigert. Bleibe im Arbeitskonto und im Stammordner desselben Repos. Führe `doppler login revoke --scope "$PWD"` aus. Bestätige den Widerruf, wenn die CLI den Pfad dieses Repos anzeigt. [Doppler-Teamverwaltung](https://docs.doppler.com/docs/workplace-team)

Der Owner sperrt das Arbeitskonto. Gemeinsam bekannte Passwörter wechseln und Portal-Sitzungen widerrufen. Zum Abschluss testet der Owner den eigenen Zugang und prüft, dass das bisherige Gerät keinen Zugriff mehr hat.
