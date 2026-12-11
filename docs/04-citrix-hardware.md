# Citrix a hardware

Cíl: nativní vzdálené Windows, bez plošného přemapování lokálních zkratek do Citrixu. Výjimky mají být úzké, zdůvodněné a regresně testované.

| ID | Požadavek | Stav |
| --- | --- | --- |
| CTX-01 | Ctrl+C/V/A, Ctrl+šipky a diakritika v PSPadu | REALIZOVÁNO / PASS (levý Ctrl, před novou změnou) |
| CTX-02 | Win+E/R, Win+Shift+S otevřou průzkumník, Spustit, výstřižky; Alt+Tab/F4 přepíná/zavírá Windows okna | REALIZOVÁNO / PASS dříve; znovu test po HW-01 |
| CTX-03 | F2/F5 a Alt+F4 bez Fn | REALIZOVÁNO / PASS (04b) |
| HW-01 | Logitech K860: vlevo od mezerníku ctrl = Ctrl, opt/start = Windows, cmd/alt = Alt ve vzdálených Windows | REALIZOVÁNO / TEST |
| HW-02 | Pravý Opt/Ctrl Logitech má fungovat jako Ctrl v macOS i Citrixu | REALIZOVÁNO / TEST – device Simple Modification right_option → right_control |
| HW-03 | Vestavěná klávesnice zůstává nativní; ostatní externí klávesnice nepřebírají specifické opravy Logitech | REALIZOVÁNO / PASS pro vestavěnou; jiné externí netestovány |
| HW-04 | Stabilní automatická inicializace Karabineru po restartu a připojení klávesnice | POPTÁVÁNO / NEREALIZOVÁNO – příčina občasného selhání nepotvrzena; test otevřený |

## HW-01 – mapování levých modifikátorů

| Fyzický popisek K860 | Lokální macOS (beze změny) | Citrix – cílový výsledek |
| --- | --- | --- |
| ctrl | Ctrl | Ctrl |
| opt/start | Option | Win |
| cmd/alt | Command | Alt |

Modul 04c mění left_option na left_command a left_command na left_option, pouze pro zařízení vendor 1133/product 45913 a aplikaci s bundle ID začínajícím com.citrix. Předpoklad: fyzické levé klávesy vysílají právě tyto key codes, stejně jako odpovídající popisky macOS. Ověřit skutečnou klávesnicí. Pokud selže, zkontrolovat raw input v EventVieweru a případně vrátit jen 04c. Pravý Ctrl a ostatní zařízení neměníme.

Referenční Citrix: Scancode, Don't sync, Active HDX session, česká klávesnice Windows. 04b musí být poslední. Přenos dat mezi Macem a Citrixem není v rozsahu klávesového profilu.
