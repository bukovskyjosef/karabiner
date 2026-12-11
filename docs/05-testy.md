# Akceptační testy

## Revize `da9c934` – nativní mazání a Enter ve Finderu, 11. 12. 2026

**Výsledek: 3/3 PASS.** Potvrzeno uživatelem. Cílená akceptace uzavřena.

| ID | Vstup ve Finderu | Očekávaný výsledek | Výsledek |
| --- | --- | --- | --- |
| FND-08 | Samotný Delete | Vybraný soubor zůstane na místě | PASS |
| FND-08 | Cmd+Backspace | Přesun zkušebního souboru do koše | PASS |
| FND-07 | Enter na vybraném souboru | Aktivace přejmenování | PASS |

Shift+Delete a Cmd+Option+Backspace nejsou nově mapovány; trvalé mazání nebylo testováno a destruktivní test není pro tuto změnu nutný. Potvrzení názvu nebylo samostatně testováno. Ostatní moduly a Citrix se nemění.

## Revize `2ceced0` – cílená lokální akceptace 11. 12. 2026

**Výsledek: 5/5 PASS.** Potvrzeno uživatelem. Bez dalších poznámek. Citrix a širší regresní testy záměrně odloženy.

Po stažení a importu (viz [README](../README.md)) ověř následující. Testuj na neuložené práci jen tam, kde nehrozí ztráta dat; pro zavírání použij prázdné okno.

| ID | Prostředí / vstup | Očekávaný výsledek | Výsledek |
| --- | --- | --- | --- |
| SYS-01 | Mac: fyzický Ctrl+E | Žádné globální otevření Finderu | PASS |
| APP-02 | Desktopové Teams: Cmd+E | Hledání v Teams, žádný Finder | PASS |
| SYS-02 | Mac: Cmd+Shift+S | Žádný screenshot vyvolaný vlastním pravidlem; nativní aplikační funkce dovolena | PASS |
| SYS-02 | Mac: Cmd+Shift+4 | Nativní výřez | PASS |
| SYS-02 | Mac: Ctrl+Cmd+Shift+4 | Výřez do schránky | PASS |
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
