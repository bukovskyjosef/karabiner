# Akceptační testy

## Aktuální revize – čeká na test

Po stažení a importu (viz [README](../README.md)) ověř následující. Testuj na neuložené práci jen tam, kde nehrozí ztráta dat; pro zavírání použij prázdné okno.

| ID | Prostředí / vstup | Očekávaný výsledek | Výsledek |
| --- | --- | --- | --- |
| SYS-01 | Mac: fyzický Ctrl+E a Cmd+E | Žádné globální otevření Finderu | Čeká |
| APP-02 | Desktopové Teams: Cmd+E | Hledání v Teams, žádný Finder | Čeká |
| SYS-02 | Mac: Cmd+Shift+S, případně fyzické opt/start+Shift+S | Žádný screenshot vyvolaný vlastním pravidlem; nativní aplikační funkce dovolena | Čeká |
| SYS-02 | Mac: Cmd+Shift+4; Ctrl+Cmd+Shift+4 | Nativní výřez; druhá zkratka do schránky | Čeká |
| HW-01 | Citrix: fyzické opt/start samostatně | Nabídka Start | Čeká |
| CTX-02 | Citrix: opt/start+E/R/Shift+S | Průzkumník / Spustit / výstřižky Windows | Čeká |
| CTX-02 | Citrix: cmd/alt+Tab a cmd/alt+F4 | Přepnutí aplikace / zavření okna | Čeká |
| CTX-01 | Citrix: levý Ctrl+C/V/A a Ctrl+←/→ | Nativní Windows chování uvnitř vzdálené relace | Čeká |
| CTX-01/03 | Citrix: Č/Ř/Š v PSPadu, F2/F5 | Bez regresí | Čeká |
| HW-03 | Mac: Cmd+C/V, Option+šipky, Alt+Tab, F5 v Chrome | Dosavadní chování beze změny | Čeká |
| HW-03 | Vestavěná klávesnice | Nativní chování | Čeká |

## Další otevřené testy

- EDT-03: Ctrl+Z/Y v textovém editoru.
- EDT-04/09: ukládání a formátování v Jira/Confluence.
- HW-02: pravý Ctrl v obou prostředích.
- HW-04: restart, přihlášení a opětovné připojení externí klávesnice.
- DEV-01/02: odloženo do samostatné etapy.

PASS zapisuj až po potvrzení uživatelem. Při regresi zaznamenej konkrétní aplikaci, fyzickou klávesu, skutečný key code a případnou chybu. Záloha vzniká při importu.
