# Karabiner-Elements – Windows-like ovládání macOS

Kompletní konfigurace [Karabiner-Elements](https://karabiner-elements.pqrs.org/) pro externí klávesnice na Macu, s důrazem na nativní chování vzdálených Windows v Citrix Workspace.

**Jediným zdrojem pravdy je [karabiner.json](karabiner.json).** Obsahuje celý profil, pravidla, pořadí, stav zařízení, Simple Modifications i typ virtuální klávesnice. Samostatné JSON soubory jednotlivých modulů byly odstraněny jako duplicity; jejich původní verze zůstávají v historii Gitu.

## Rychlý start

Požadavky: macOS, nainstalovaný a funkční Karabiner-Elements, Git a Python 3.8 nebo novější. Referenční export byl pořízen s Karabiner-Elements 17.0.0 (zaznamenaná verze macOS 27.2.1); nejde o deklaraci minimální kompatibility.

Poprvé naklonuj repozitář mimo konfigurační adresář Karabineru:

```bash
git clone https://github.com/bukovskyjosef/karabiner.git
cd karabiner
python3 scripts/config.py check
python3 scripts/config.py import
```

Při každé další změně stačí ve složce repozitáře:

```bash
git pull --ff-only && python3 scripts/config.py import
```

Import ověří syntaxi JSON a základní strukturu profilů/pravidel, zazálohuje aktuální konfiguraci (pokud se liší) a atomicky nahradí `~/.config/karabiner/karabiner.json`. Identická konfigurace se nepřepisuje. Skript nevyžaduje sudo, nestahuje sám změny a nepoužívá symbolické odkazy.

Karabiner by měl změnu automaticky načíst. Ověř v aplikaci vybraný profil a proveď regresní test; skript neověřuje úplnou kompatibilitu všech manipulátorů ani stav běžící aplikace.

### Export lokálních změn do Gitu

Pokud něco změníš přímo v Karabineru, nejprve aktualizuj repozitář (vyřeš případné lokální změny), potom:

```bash
python3 scripts/config.py export
git diff -- karabiner.json
git add karabiner.json
git commit -m "Update keyboard configuration"
git push
```

Export kopíruje aktuální soubor z Macu do repozitáře. Nic automaticky necommituje ani nepushuje. Před publikací zkontroluj diff, zejména identifikátory zařízení, cesty a shell příkazy: repozitář je veřejný.

### Záloha a návrat zpět

Zálohy před importem jsou mimo Git:

```text
~/.config/karabiner/manual-backups/karabiner-YYYYMMDD-HHMMSS-ffffff.json
```

Pro návrat ke konkrétní záloze zobraz její název pomocí:

```bash
ls -t ~/.config/karabiner/manual-backups/
```

Poté zkopíruj zvolený soubor (nahraď NAME skutečným názvem):

```bash
cp -p ~/.config/karabiner/manual-backups/NAME.json ~/.config/karabiner/karabiner.json
```

Pro trvalé vrácení změny v repozitáři použij standardní git revert a následný import. Před importem si ulož případné lokální změny, které chceš verzovat.

## Struktura

```text
karabiner.json       # kompletní konfigurace, jediný zdroj pravdy
scripts/config.py   # check / import / export
README.md           # instalace a technická dokumentace
docs/               # katalog požadavků a akceptačních testů
.gitignore          # lokální pomocné soubory
```

## Principy a pořadí

- Windows-like mapování se vztahuje na externí klávesnice s povoleným Modify events.
- Vestavěná klávesnice je z komplexních pravidel vyloučena.
- Citrix je vyloučen z obecných přemapování. Výjimkou je modul 04b (F1–F12) a nový modul 04c pro levé modifikátory Logitech v Citrixu; zařízení-specifické Simple Modifications platí i v Citrixu.
- Modifikátory se globálně neprohazují. Ctrl zůstává Ctrl, Cmd zůstává Cmd a Option odpovídá Alt.
- V lokálních systémových zkratkách se Cmd používá jako ekvivalent Win pouze pro vybrané akce. Lokální otevření Finderu a výstřižky tímto způsobem jsou výslovně mimo rozsah. V Citrixu má fyzický popisek Start znamenat Win a popisek Alt znamenat Alt.

Aktivní profil: Default profile. V konfiguraci je osm aktivních pravidel (81 manipulátorů). Pořadí shora dolů:

| Modul | Počet | Rozsah |
| --- | ---: | --- |
| 01 – Common shortcuts | 18 | Lokální aplikace mimo výjimky |
| 02 – Text navigation | 14 | Lokální aplikace mimo výjimky a Finder |
| 03 – Browser shortcuts | 19 | Chrome |
| 04 – System shortcuts | 6 | Lokální aplikace mimo Citrix |
| 05 – Finder shortcuts | 8 | Finder |
| 06 – VS Code | 2 | VS Code; vyžaduje doplňkové keybindings |
| 04c – Citrix Logitech left modifiers | 2 | Logitech K860 pouze v Citrixu |
| 04b – Standard function keys | 12 | Externí klávesnice včetně Citrixu |

**04b musí být poslední**, protože Karabiner použije první odpovídající komplexní manipulátor. Jinak zachytí F2, F5, F11 nebo Alt+F4 před specifičtějšími pravidly.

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
| Win+R | Spotlight |
| Win+L | Zamknout Mac |

Alt+Tab používá `to_if_other_key_pressed`, takže lze držet Alt a opakovaně mačkat Tab. Jde o nativní přepínač **aplikací**, nikoli jednotlivých oken. Tento modul mění původní Cmd+R/L i v lokálních vývojářských aplikacích. Cmd+E a Cmd+Shift+S už nezachytává. Teams zachovává nativní Cmd+E pro hledání; Ctrl+E není požadováno. Výstřižky na Macu zůstávají nativní (Cmd+Shift+3/4/5, s Ctrl pro kopii do schránky u 3/4).

### 05 – Finder shortcuts

| Vstup | Akce |
| --- | --- |
| F2 | Přejmenovat |
| Cmd+Backspace | Přesunout do koše (nativní macOS, bez mapování) |
| Cmd+Option+Backspace | Trvale odstranit (nativní macOS, bez mapování) |
| Alt+↑ | Nadřazená složka |
| Alt+← / → | Zpět / vpřed |
| Ctrl+Shift+N | Nová složka |
| Ctrl+T | Nová karta |
| Ctrl+L | Přejít do složky (Cmd+Shift+G) |
| Ctrl+C, poté Ctrl+Shift+V | Přesunout zkopírované soubory |

Ctrl+C/V/A zajišťuje obecný modul 01. Enter zůstává nativní (přejmenování vybraného souboru, potvrzení názvu). F2 zůstává doplňkovým aliasem pro přejmenování. Mazání souborů samotným Delete nebo Shift+Delete ve stylu Windows je výslovně OUT OF SCOPE: obě kombinace jsou bez vlastního přemapování. Přesun souborů přes Ctrl+X a Ctrl+V není implementován.

### 06 – VS Code (pilot)

Pravidlo převádí Ctrl+C/V na interní kombinace Ctrl+Alt+Shift+Cmd+C/V. Samo o sobě nezajišťuje kopírování ani vkládání: VS Code musí mít odpovídající uživatelské zkratky v `keybindings.json`, které rozlišují editor, terminál a výběr v terminálu.

Tento soubor VS Code v repozitáři není. Modul 06 je v úplném exportu aktivní; pokud nemáš odpovídající keybindings, vypni jej v Karabineru a změnu případně exportuj. Cílem budoucí konfigurace je zachovat Ctrl+C jako přerušení procesu v terminálu bez výběru a umožnit kopírování při výběru. Plný Windows-like profil VS Code ani samostatného terminálu zatím není dokončen.

### 04c – Citrix Logitech left modifiers

Pouze Logitech K860 (1133/45913) a aktivní aplikace Citrix: left_option ↔ left_command. Cílem je respektovat fyzické popisky opt/start a cmd/alt; jde o implementovanou hypotézu vyžadující ověření skutečných vstupních key codes a regresní test ve vzdálených Windows. Lokální macOS a ostatní klávesnice se nemění.

### 04b – Standard function keys

Převádí F1–F12 na odpovídající Fn+F1–F12, pokud systémová proměnná `system.use_fkeys_as_standard_function_keys` není true. Zachovává volitelné modifikátory a platí i v Citrixu. Specifičtější pravidla musí mít přednost.

## Zařízení a doprovodné nastavení

V uloženém JSONu jsou dvě individuální konfigurace zařízení: Apple klávesnice (vendor 1452, product 835, ignore true) a Logitech ERGO K860 (vendor 1133, product 45913, ignore false). Logitech má skutečně uložené Simple Modification `right_option → right_control`, nikoli jen návrh. Tato změna platí i v Citrixu a znamená ztrátu pravého Option/AltGr. Funkční výsledek pravého Ctrl ještě nemáme potvrzený akceptačním testem. Virtuální klávesnice má typ ISO.

Následující nastavení jsou mimo JSON a import je nemění:

| Oblast | Referenční nastavení |
| --- | --- |
| Logitech ERGO K860 | Režim macOS (Fn+O), standardní F1–F12 (Fn Lock, Fn+Esc) |
| macOS | Výchozí modifikační klávesy; povolené služby a oprávnění Karabineru |
| Citrix Keyboard input mode | Scancode |
| Citrix Keyboard layout synchronization | Don't sync |
| Citrix System shortcuts take effect on | Active HDX session |
| Vzdálené Windows | České rozložení klávesnice |
| VS Code | Vlastní keybindings.json; není součástí tohoto repozitáře |

Při připojení nové externí klávesnice zkontroluj v Karabineru Devices → Modify events. Import není úplnou zálohou celého pracovního prostředí: systémové oprávnění, režim fyzické klávesnice, nastavení Citrixu a VS Code zůstávají samostatné.

## Požadavky a jejich stav

Aktuální lidsky čitelný katalog je v [docs/README.md](docs/README.md). Rozlišuje implementaci v Gitu, potvrzené testy, poptávané neimplementované funkce a explicitní out-of-scope. Po každé změně konfigurace aktualizuj i příslušný požadavek; existence pravidla není důkaz úspěšného testu.

## Ověření a údržba

Při každé změně nejprve zazálohuj konfiguraci, měň pouze jeden modul, zkontroluj jeho pořadí a proveď regresní test.

- Lokální macOS: Ctrl+C/V/A, Ctrl+šipky, Home/End včetně Shift, Chrome karty a zoom, Alt+Tab, Alt+F4, Finder F2, nativní Enter a Cmd+Backspace; samotný Delete nesmí přesouvat soubory do koše.
- Citrix: Ctrl+C/V **uvnitř vzdálených Windows**, Ctrl+šipky, Win+E/R/Shift+S, Alt+Tab/F4, F2/F5, česká diakritika v PSPadu.
- Vestavěná klávesnice: zachované nativní chování.
- Po restartu: ověř, že se Karabiner a virtuální HID ovladač inicializovaly a externí klávesnice je skutečně přemapována.

V předchozím ručním testování prošla navigace v textu, Chrome včetně opravy zoomu, systémové zkratky, standardní F-klávesy a Finder. Ctrl+Z/Y, rozšířené formátování, pravý Ctrl, nové mapování levých modifikátorů v Citrixu, VS Code a stabilita po restartu nemají v této dokumentaci potvrzený kompletní akceptační test. Repozitář neobsahuje automatizované testy; uvedené mapování je popis uložených pravidel, nikoli záruka shodného chování ve všech aplikacích.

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
