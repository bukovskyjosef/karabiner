# Katalog požadavků

Zdrojem skutečného nastavení zůstává [karabiner.json](../karabiner.json). Katalog zachycuje požadavky a výsledky dosavadních testů. Lokální část změn z revize `2ceced0` byla 11. 12. 2026 potvrzena uživatelem (5/5 cílených testů PASS); Finder v revizi `da9c934` byl 11. 12. 2026 rovněž potvrzen (3/3 cílených testů PASS). Citrix a úplná regrese zatím nejsou ověřeny.

| Stav | Význam |
| --- | --- |
| REALIZOVÁNO / PASS | Implementováno nebo nativně dostupné a dříve ručně potvrzeno v uvedeném rozsahu. Po změně může být potřeba regrese. |
| REALIZOVÁNO / TEST | Implementováno nebo zajištěno odstraněním konfliktního mapování, ale výsledek není potvrzen. |
| POPTÁVÁNO / NEREALIZOVÁNO | Požadavek existuje, řešení zatím není kompletní. |
| ODLOŽENO | Známý požadavek, nyní se na něm nepracuje. |
| OUT OF SCOPE | Záměrně se nebude implementovat; nejedná se o chybu ani otevřený úkol. |
| NEPOPTÁVÁNO | Známý rozdíl systémů bez schváleného požadavku. |

## Oblasti

| Dokument | Obsah |
| --- | --- |
| [Obecné zkratky a editace](01-editace.md) | Kopírování, navigace v textu, Jira/Confluence |
| [Aplikace a prohlížeč](02-aplikace.md) | Chrome, Teams, VS Code a terminály |
| [Systém a Finder](03-system-finder.md) | Okna, soubory, screenshoty, explicitní výjimky |
| [Citrix a hardware](04-citrix-hardware.md) | Modifikátory, funkční klávesy, stabilita |
| [Akceptační testy](05-testy.md) | Aktuální testovací sada, očekávané výsledky |

## Aktuální priority

1. SYS-01 / APP-02: **PASS** – Ctrl+E neotevírá Finder, Cmd+E hledá v desktopových Teams. Ctrl+E v Teams není požadováno.
2. SYS-02 / CTX-02: **lokální PASS**, Citrix čeká – Cmd+Shift+S nevyvolá výstřižek, nativní Cmd+Shift+4 a Ctrl+Cmd+Shift+4 fungují.
3. FND-08 / FND-07: **PASS (3/3 cílených testů)** – nativní mazání souborů a Enter ve Finderu; emulace Delete, Shift+Delete a Enter pro otevření souboru je OUT OF SCOPE.
4. HW-01: **TEST** – fyzické opt/start = Win, cmd/alt = Alt v Citrixu; odloženo do dalšího testování.

Cílená lokální akceptace včetně změny Finderu je uzavřena. Citrix a širší regresní testy byly záměrně vynechány a zůstávají otevřené. Uživatel nyní pokračuje běžným používáním macOS; další úpravy podle skutečných problémů. Další práce: pravý Ctrl, Ctrl+Z/Y, formátování, stabilita po restartu. VS Code zůstává odložený.

## Pravidla údržby

Nové poptávce přiděl stabilní ID, popis cíle, rozsah, stav a akceptační kritéria. Po implementaci přejdi na TEST; PASS až po potvrzení uživatelem. Explicitní výjimky nemaž při rozšiřování profilu. Při změnách udržuj v souladu JSON, README a tento katalog.
