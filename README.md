# Karabiner-Elements – Windows-like ovládání macOS

Modulární konfigurace [Karabiner-Elements](https://karabiner-elements.pqrs.org/) pro uživatele zvyklého na Windows, který pracuje na macOS a současně používá vzdálené Windows přes Citrix Workspace.

Cílem je sjednotit svalovou paměť při každodenní práci, nikoli plošně prohodit Ctrl a Cmd. Jednotlivé klávesové zkratky se překládají na odpovídající akce macOS, zatímco vestavěná klávesnice MacBooku a vzdálené prostředí mají zůstat co nejblíže nativnímu chování.

## Principy

- Windows-like mapování se vztahuje na **externí klávesnice**, pro které je v Karabineru povoleno Modify events.
- Vestavěná klávesnice je z pravidel vyloučena pomocí `is_built_in_keyboard: false`.
- Citrix je vyloučen z obecných přemapování pomocí prefixu bundle identifieru `com.citrix.`. Výjimkou je modul 04b, který zajišťuje standardní F1–F12 i v Citrixu.
- Modifikátory macOS se globálně neprohazují. Ctrl zůstává Ctrl, Cmd zůstává Cmd a Option odpovídá Alt.
- V systémových zkratkách se fyzická klávesa Cmd používá také jako ekvivalent Win. Vybrané původní Cmd zkratky tím získávají jiný význam.
- Pravidla jsou samostatná, aby bylo možné je jednotlivě testovat, vypínat a upravovat.

## Obsah repozitáře

V adresáři [complex-modifications](complex-modifications/) je sedm samostatných pravidel (82 manipulátorů). Soubory představují jednotlivé objekty pravidel, nikoli kompletní export souboru `karabiner.json`.

| Modul | Rozsah | Počet | Účel |
| --- | --- | ---: | --- |
| [01 – Common shortcuts](complex-modifications/Windows-like%2001%20-%20Common%20shortcuts.json) | Lokální aplikace mimo výjimky | 18 | Běžné pracovní a formátovací zkratky |
| [02 – Text navigation](complex-modifications/Windows-like%2002%20-%20Text%20navigation.json) | Lokální aplikace mimo výjimky a Finder | 14 | Pohyb, výběr a mazání textu |
| [03 – Browser shortcuts](complex-modifications/Windows-like%2003%20-%20Browser%20shortcuts.json) | Google Chrome | 19 | Karty, navigace, zoom, funkční klávesy |
| [04 – System shortcuts](complex-modifications/Windows-like%2004%20-%20System%20shortcuts.json) | Lokální aplikace mimo Citrix | 8 | Alt+Tab, Alt+F4, Win zkratky |
| [05 – Finder shortcuts](complex-modifications/Windows-like%2005%20-%20Finder%20shortcuts.json) | Finder | 9 | Práce se soubory a složkami |
| [06 – VS Code](complex-modifications/Windows-like%2006%20-%20VS%20Code.json) | Visual Studio Code | 2 | Pilotní přemapování Ctrl+C/V, vyžaduje doplňkové keybindings |
| [04b – Standard function keys](complex-modifications/Windows-like%2004b%20-%20Standard%20function%20keys.json) | Externí klávesnice včetně Citrixu | 12 | Standardní F1–F12 |

Další soubory:

- [order.txt](complex-modifications/order.txt) – pořadí pravidel shora dolů.
- [changed-settings.txt](changed-settings.txt) – uložený přehled nastavení: Karabiner-Elements 17.0.0, macOS 27.2.1, ISO virtuální klávesnice, 2 konfigurovaná zařízení a 7 povolených komplexních pravidel. Jde o zaznamenané hodnoty, nikoli deklaraci minimálních podporovaných verzí.

## Instalace a obnovení

1. Nainstaluj Karabiner-Elements z [oficiálního webu](https://karabiner-elements.pqrs.org/) a povol požadované systémové služby, ovladač a oprávnění.
2. V macOS ponech výchozí mapování modifikačních kláves. V Karabineru zkontroluj **Devices → Modify events** u každé požadované externí klávesnice.
3. Před změnami zazálohuj existující konfiguraci:

   ```bash
   cp -p ~/.config/karabiner/karabiner.json \
     ~/.config/karabiner/karabiner.backup-$(date +%Y%m%d-%H%M%S).json
   ```

4. Otevři **Complex Modifications → Add your own rule**, vlož obsah příslušného JSON souboru a ulož jej. Takto přidej jednotlivé moduly. Pokud editor nepřijme exportovaný atribut `enabled`, odstraň pouze tento atribut z vkládaného objektu.
5. Uspořádej pravidla podle [order.txt](complex-modifications/order.txt).
6. Modul 06 aktivuj až po doplnění a otestování odpovídajících zkratek VS Code (viz níže).
7. Ověř lokální zkratky, Citrix a vestavěnou klávesnici. Až poté považuj konfiguraci za funkční.

### Pořadí pravidel (důležité)

```text
01  Common shortcuts
02  Text navigation
03  Browser shortcuts
04  System shortcuts
05  Finder shortcuts
06  VS Code
04b Standard function keys
```

Karabiner použije první odpovídající komplexní manipulátor. **04b musí být poslední**, jinak zachytí F2, F5, F11 nebo Alt+F4 před specifičtějšími pravidly pro Finder, Chrome a systémové zkratky. Po přidání nového pravidla pořadí zkontroluj.

## Přehled klávesových zkratek

Zkratky níže označují fyzické klávesy externí klávesnice. Alt znamená Option, Win znamená Cmd. Výsledná akce závisí na aktivní aplikaci.

### 01 – Common shortcuts

| Vstup | Akce / překlad |
| --- | --- |
| Ctrl+C / V / X | Kopírovat / vložit / vyjmout (Cmd+C / V / X) |
| Ctrl+A | Vybrat vše |
| Ctrl+Z / Y | Zpět / znovu (Cmd+Z / Cmd+Shift+Z) |
| Ctrl+S / Shift+Ctrl+S | Uložit / uložit jako nebo akce aplikace |
| Ctrl+F / P / O / N | Hledat / tisk / otevřít / nový dokument nebo okno |
| Ctrl+W / Q | Zavřít kartu či okno / ukončit aplikaci |
| Ctrl+B / I / U | Tučné / kurzíva / podtržení |
| Ctrl+Shift+M | Cmd+Shift+M (inline code v podporovaném editoru) |
| Ctrl+Shift+S | Cmd+Shift+S (např. přeškrtnutí v Jira/Confluence) |

Výjimky: Citrix, Terminal, iTerm2 a VS Code. Formátovací zkratky mohou mít mimo textový editor jiný význam.

### 02 – Text navigation

| Vstup | Akce / překlad |
| --- | --- |
| Ctrl+← / → | Pohyb po slovech (Option+← / →) |
| Ctrl+Shift+← / → | Výběr po slovech |
| Home / End | Začátek / konec řádku (Cmd+← / →) |
| Shift+Home / End | Výběr do začátku / konce řádku |
| Ctrl+Home / End | Začátek / konec dokumentu (Cmd+↑ / ↓) |
| Ctrl+Shift+Home / End | Výběr do začátku / konce dokumentu |
| Ctrl+Backspace / Delete | Smazání předchozího / následujícího slova |

Výjimky: Citrix, Terminal, iTerm2, VS Code a Finder. Pravidla nerozlišují textové pole od ostatních částí aplikace.

### 03 – Browser shortcuts (Chrome)

| Vstup | Akce |
| --- | --- |
| Ctrl+T / Ctrl+Shift+T | Nová karta / obnovení zavřené karty |
| Ctrl+Tab / Ctrl+Shift+Tab | Následující / předchozí karta |
| Ctrl+Shift+N / W | Anonymní okno / zavřít okno |
| Ctrl+L | Adresní řádek |
| Ctrl+R / F5 | Obnovit stránku |
| Ctrl+Shift+R / Shift+F5 | Obnovit bez cache |
| Ctrl+D | Přidat záložku |
| Ctrl++ / Ctrl+= | Zvětšit obsah |
| Ctrl+− (numerická klávesnice) | Zmenšit obsah |
| Ctrl+0 (hlavní i numerická klávesnice) | Výchozí velikost |
| F11 | Celá obrazovka |

**České rozložení:** zvětšení používá ověřenou fyzickou klávesu `hyphen` s Cmd. Vstupy `hyphen`, `1` a `keypad_plus` s Ctrl jsou na ni přesměrovány. Neexistuje podmínka pro konkrétní vstupní jazyk; při použití jiného rozložení může zejména Ctrl+1 kolidovat s přepínáním karet. Pro další rozložení je potřeba pravidlo upravit.

### 04 – System shortcuts

| Vstup | Akce v macOS |
| --- | --- |
| Alt+Tab / Alt+Shift+Tab | Přepínání aplikací vpřed / zpět |
| Alt+F4 | Zavřít kartu nebo okno; v Chrome celé okno |
| Win+E | Otevřít domovský adresář ve Finderu |
| Win+R | Spotlight |
| Win+Shift+S | Výřez obrazovky do schránky |
| Win+L | Zamknout Mac |

Alt+Tab používá `to_if_other_key_pressed`, takže lze držet Alt a opakovaně mačkat Tab. Jde o nativní přepínač **aplikací**, nikoli jednotlivých oken. Tento modul mění původní Cmd+E/R/L a Cmd+Shift+S i v lokálních vývojářských aplikacích.

### 05 – Finder shortcuts

| Vstup | Akce |
| --- | --- |
| F2 | Přejmenovat |
| Delete | Přesunout do koše |
| Alt+↑ | Nadřazená složka |
| Alt+← / → | Zpět / vpřed |
| Ctrl+Shift+N | Nová složka |
| Ctrl+T | Nová karta |
| Ctrl+L | Přejít do složky (Cmd+Shift+G) |
| Ctrl+C, poté Ctrl+Shift+V | Přesunout zkopírované soubory |

Ctrl+C/V/A zajišťuje obecný modul 01. Enter zůstává nativní (např. potvrzení přejmenování). Přesun souborů přes Ctrl+X a Ctrl+V není implementován. Delete se může jinak chovat v textovém poli Finderu než v seznamu souborů.

### 06 – VS Code (pilot)

Pravidlo převádí Ctrl+C/V na interní kombinace Ctrl+Alt+Shift+Cmd+C/V. Samo o sobě nezajišťuje kopírování ani vkládání: VS Code musí mít odpovídající uživatelské zkratky v `keybindings.json`, které rozlišují editor, terminál a výběr v terminálu.

Tento soubor VS Code v repozitáři není. Bez něj modul raději vypni. Cílem budoucí konfigurace je zachovat Ctrl+C jako přerušení procesu v terminálu bez výběru a umožnit kopírování při výběru. Plný Windows-like profil VS Code ani samostatného terminálu zatím není dokončen.

### 04b – Standard function keys

Převádí F1–F12 na odpovídající Fn+F1–F12, pokud systémová proměnná `system.use_fkeys_as_standard_function_keys` není true. Zachovává volitelné modifikátory a platí i v Citrixu. Specifičtější pravidla musí mít přednost.

## Doprovodné nastavení mimo repozitář

Následující nastavení vychází z dosavadního ladění s Logitech ERGO K860 a Citrix Workspace; samotné JSON soubory je nenastavují.

| Oblast | Referenční nastavení |
| --- | --- |
| Logitech ERGO K860 | Režim macOS (Fn+O), standardní F1–F12 (Fn Lock, Fn+Esc) |
| macOS | Výchozí modifikační klávesy |
| Karabiner | Modify events zapnuto pro požadované externí klávesnice; ISO virtuální klávesnice |
| Citrix Keyboard input mode | Scancode |
| Citrix Keyboard layout synchronization | Don't sync |
| Citrix System shortcuts take effect on | Active HDX session |
| Vzdálené Windows | České rozložení klávesnice |

Tato konfigurace Citrixu byla zvolena zejména kvůli mrtvým klávesám (diakritika v PSPadu), funkčním klávesám a Ctrl+šipkám. Nesouvisí s oprávněním k přenosu dat nebo sdílené schránce.

**Pravý Ctrl na K860:** fyzická klávesa Opt/Ctrl v režimu macOS odesílá `right_option`. Navržené doplňkové zařízení-specifické Simple Modification je `right_option → right_control` pouze pro Logitech (vendor ID 1133, product ID 45913). Tato úprava není v repozitáři uložena ani zde ověřena jako nasazená; znamená ztrátu pravého Option/AltGr. Nepoužívej ji plošně na jiné klávesnice.

Repozitář zatím neobsahuje úplný `karabiner.json`, nastavení jednotlivých zařízení, Simple Modifications, export nastavení Citrixu ani VS Code keybindings. Pro kompletní obnovu je tedy třeba tyto části doplnit ručně.

## Ověření a údržba

Při každé změně nejprve zazálohuj konfiguraci, měň pouze jeden modul, zkontroluj jeho pořadí a proveď regresní test.

- Lokální macOS: Ctrl+C/V/A, Ctrl+šipky, Home/End včetně Shift, Chrome karty a zoom, Alt+Tab, Alt+F4, Finder F2.
- Citrix: Ctrl+C/V **uvnitř vzdálených Windows**, Ctrl+šipky, Win+E/R/Shift+S, Alt+Tab/F4, F2/F5, česká diakritika v PSPadu.
- Vestavěná klávesnice: zachované nativní chování.
- Po restartu: ověř, že se Karabiner a virtuální HID ovladač inicializovaly a externí klávesnice je skutečně přemapována.

V předchozím ručním testování prošla navigace v textu, Chrome včetně opravy zoomu, systémové zkratky, standardní F-klávesy a Finder. Ctrl+Z/Y, rozšířené formátování, pravý Ctrl, VS Code a stabilita po restartu nemají v této dokumentaci potvrzený kompletní akceptační test. Repozitář neobsahuje automatizované testy; uvedené mapování je popis uložených pravidel, nikoli záruka shodného chování ve všech aplikacích.

## Diagnostika

| Problém | Co zkontrolovat |
| --- | --- |
| Žádné přemapování | Devices → Modify events; povolené služby na pozadí a systémový ovladač |
| Chybné F2/F5/F11/Alt+F4 | Fn Lock, pořadí pravidel a modul 04b |
| Ctrl+šipky zachytává macOS v Citrixu | Active HDX session a oprávnění Citrix Viewer |
| Nefunkční diakritika v Citrixu | Scancode, Don't sync a české rozložení Windows |
| Nefunkční pravý Ctrl | EventViewer → skutečný key code; Simple Modifications konkrétního zařízení |
| Ctrl+C/V nefunguje ve VS Code | Doplňkové keybindings, nebo vypnout pilotní modul 06 |
| Zoom v Chrome | Rozložení klávesnice, fyzické key codes v EventVieweru |

Užitečný diagnostický příkaz (pouze čtení):

```bash
systemextensionsctl list | grep -i karabiner
```

Očekávaný stav ovladače je `[activated enabled]`. Samotný stav ovladače ještě nezaručuje funkčnost všech pravidel.

## Dokumentace

- [Karabiner-Elements – dokumentace](https://karabiner-elements.pqrs.org/docs/)
- [Karabiner – pořadí zpracování komplexních pravidel](https://karabiner-elements.pqrs.org/docs/json/complex-modifications-manipulator-evaluation-priority/)
- [Karabiner – standardní funkční klávesy na externích klávesnicích](https://karabiner-elements.pqrs.org/docs/json/expert-complex-modifications-examples/swap-function-keys-on-external-keyboards/)
- [Citrix Workspace for Mac – Keyboard](https://docs.citrix.com/us/en/citrix-workspace-app-for-mac/devices/keyboard.html)
- [Apple – klávesové zkratky macOS](https://support.apple.com/en-us/102650)
- [Google Chrome – klávesové zkratky](https://support.google.com/chrome/answer/157179)
- [Visual Studio Code – Key Bindings](https://code.visualstudio.com/docs/configure/keybindings)
