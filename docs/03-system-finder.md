# Systém a Finder

Rozsah: lokální macOS na externí klávesnici. Win v kontextu zbývajících lokálních mapování znamená Cmd; fyzické popisky Logitech ve vzdálených Windows řeší HW-01.

| ID | Požadované chování | Stav |
| --- | --- | --- |
| SYS-01 | Lokální Ctrl+E, Cmd+E ani emulované Win+E nesmí být globální zkratkou pro otevření Finderu | OUT OF SCOPE pro emulaci Win+E; odstranění mapování REALIZOVÁNO / PASS (Ctrl+E na Macu, Cmd+E v Teams) |
| SYS-02 | Win+Shift+S není lokální zkratka pro výstřižky. Mac používá nativní Cmd+Shift+3/4/5 a Ctrl+Cmd+Shift+3/4 pro schránku | OUT OF SCOPE pro lokální emulaci; odstranění REALIZOVÁNO / PASS (Cmd+Shift+S, Cmd+Shift+4, Ctrl+Cmd+Shift+4) |
| SYS-03 | Alt+Tab/Shift+Tab přepíná aplikace, včetně opakovaného Tab při držení Alt | REALIZOVÁNO / PASS |
| SYS-04 | Alt+F4 zavře okno nebo kartu dle aplikace; Chrome celé okno | REALIZOVÁNO / PASS |
| SYS-05 | Win+R (Cmd+R) otevře Spotlight, Win+L (Cmd+L) zamkne Mac | REALIZOVÁNO / PASS |
| FND-01 | F2 přejmenuje soubor (doplňkový alias k nativnímu Enter) | REALIZOVÁNO / PASS |
| FND-02 | Alt+↑/←/→: nadřazená složka, zpět, vpřed | REALIZOVÁNO / PASS |
| FND-03 | Ctrl+Shift+N, Ctrl+T, Ctrl+L: složka, karta, cesta | REALIZOVÁNO / PASS |
| FND-04 | Ctrl+C/V/A: kopírovat, vložit, vybrat vše | REALIZOVÁNO / PASS |
| FND-05 | Ctrl+C a následně Ctrl+Shift+V přesune soubor | REALIZOVÁNO / PASS |
| FND-06 | Přesun pomocí Ctrl+X a Ctrl+V jako ve Windows | NEPOPTÁVÁNO / NEREALIZOVÁNO |
| FND-07 | Enter zachová nativní chování Finderu: přejmenování vybraného souboru a potvrzení názvu | REALIZOVÁNO / PASS (aktivace přejmenování klávesou Enter, revize `da9c934`); potvrzení názvu nebylo samostatně testováno; otevření souboru pomocí Enter je OUT OF SCOPE |
| FND-08 | Nativní mazání ve Finderu: Cmd+Backspace do koše, Cmd+Option+Backspace trvale; samotný Delete ani Shift+Delete se nepřemapovávají | REALIZOVÁNO / PASS (Delete a Cmd+Backspace, revize `da9c934`); trvalé mazání netestováno; Windows-like mazání OUT OF SCOPE |

## Explicitní out-of-scope

- **SYS-01:** Žádné globální otevření Finderu pomocí Ctrl+E, Cmd+E nebo Win+E na lokálním Macu. Znovu nezavádět při sjednocování Windows zkratek. Nativní Win+E ve vzdálených Windows je nadále požadováno.
- **SYS-02:** Žádné lokální přemapování Win+Shift+S/Cmd+Shift+S na screenshot. Nativní macOS screenshoty ponechat; Cmd+Shift+S může mít vlastní aplikační funkci. Nativní Win+Shift+S v Citrixu nadále požadováno.

- **FND-07:** Nepřemapovávat Enter na otevření souboru. Zachovat nativní chování macOS; F2 jako alias přejmenování zůstává.
- **FND-08:** Nezavádět Delete pro přesun do koše ani Shift+Delete pro trvalé mazání ve Finderu. Používat nativní Cmd+Backspace a Cmd+Option+Backspace. Platí jen pro lokální Finder; mazání textu a vzdálené Windows se nemění.

Pozor: Ctrl+Shift+S z modulu 01 je obecná aplikační zkratka, nikoli screenshot. Byla ponechána.
