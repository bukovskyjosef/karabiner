# Aplikace a prohlížeč

## Chrome

| ID | Požadavek | Stav |
| --- | --- | --- |
| APP-01a | Ctrl+T/Shift+T, Ctrl+Tab/Shift+Tab, Ctrl+Shift+N/W: karty, anonymní okno, zavření okna | REALIZOVÁNO / PASS |
| APP-01b | Ctrl+L/R/Shift+R, F5/F11: adresa, obnovení, celá obrazovka | REALIZOVÁNO / PASS |
| APP-01c | Ctrl++ / Ctrl+=, numerické plus/minus, Ctrl+0: zoom na českém rozložení | REALIZOVÁNO / PASS |
| APP-01d | Ctrl+D, Shift+F5 | REALIZOVÁNO / TEST |
| APP-01e | Podpora zoomu při přepnutí na jiné rozložení bez konfliktu Ctrl+1 | ODLOŽENO – aktuální mapování používá fyzické key codes českého rozložení |

## Microsoft Teams

| ID | Požadavek | Stav |
| --- | --- | --- |
| APP-02 | Zachovat nativní Cmd+E pro hledání v lokálních desktopových Teams, neotevírat Finder | REALIZOVÁNO / PASS – Cmd+E potvrzeno v desktopových Teams 11. 12. 2026 (revize `2ceced0`) |
| APP-03 | Zavádět Ctrl+E jako alias vyhledávání v lokálních Teams | OUT OF SCOPE – uživatel výslovně nepožaduje |

Žádné nové pravidlo pro Teams. Webové Teams nejsou předmětem změny.

## Vývojářské nástroje

| ID | Požadavek | Stav |
| --- | --- | --- |
| DEV-01 | VS Code: Ctrl+C/V v editoru, v terminálu kopírovat výběr nebo přerušit proces bez výběru; zachovat Shift+Enter | ODLOŽENO – pilotní modul 06 je v JSON aktivní, ale chybí verzovaný keybindings.json a test |
| DEV-02 | VS Code: zbývající pracovní zkratky a navigace | POPTÁVÁNO / NEREALIZOVÁNO (odloženo) |
| DEV-03 | Samostatný Terminal a iTerm2 zachovají nativní příkazové zkratky | REALIZOVÁNO / TEST – výjimky z 01 a 02, nikoli ze systémového 04 |

Pokud není nainstalováno odpovídající VS Code keybindings, modul 06 vypni. Nepřemapovávat plošně Ctrl+C v terminálu na kopírování.
