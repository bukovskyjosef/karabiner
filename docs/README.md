# Katalog požadavků

Zdrojem skutečného nastavení zůstává [karabiner.json](../karabiner.json). Katalog zachycuje požadavky a výsledky dosavadních testů. Nasazení poslední revize na Macu zatím není ověřeno.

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

1. SYS-01 / APP-02: lokální Cmd+E nesmí otevírat Finder; zachovat nativní hledání v desktopových Teams. Ctrl+E v Teams není požadováno.
2. SYS-02 / CTX-02: Win+Shift+S pouze ve Windows, na Macu nativní screenshoty.
3. HW-01: fyzické opt/start = Win, cmd/alt = Alt v Citrixu.

Všechny tři změny jsou připravené v JSONu a čekají na akceptaci. Další práce: pravý Ctrl, Ctrl+Z/Y, formátování, stabilita po restartu. VS Code zůstává odložený.

## Pravidla údržby

Nové poptávce přiděl stabilní ID, popis cíle, rozsah, stav a akceptační kritéria. Po implementaci přejdi na TEST; PASS až po potvrzení uživatelem. Explicitní výjimky nemaž při rozšiřování profilu. Při změnách udržuj v souladu JSON, README a tento katalog.
