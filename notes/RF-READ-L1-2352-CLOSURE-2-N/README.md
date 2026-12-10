# RF-READ-L1: autonomní zápis, nativní čtení a přesné překážky spojení

**NON-CANONICAL · L1 · podklad pro v120 · 10. prosince 2026.**

Navazuje na [první celý balík](../RF-READ-L1-2352-v120/README.md), zveřejněný
na revizi `b93af33dd7dc2f204f8b0972ecbcd643fefae910`.
Aktivní veřejnou autoritou při výpočtu zůstával Canon v119 na main
`aec3b579fe6ec3c77d44a555bc2f773017ded43f`.

## Výsledek

- **Skutečný autonomní zápis:** nová připravená rodina na toru 4×2 provede
  pouze původním H3 po 312 ticích vratný zápis směru skalárního proudu.
  Všech 750 vstupů včetně 25 nezávislých obsazení pamětí prošlo dvěma
  různými celočíselnými implementacemi. Úplný účet je 112/202/202.
- **Harmonický odečet záznamu:** pro původně nulové paměťové fáze je
  `Tr(J rho^m)+Tr(rho^n)` přesně 7 při kladném a 2 při záporném proudu.
  Tento závěrečný stopový odečet ještě není nativním výstupem téže soustavy.
- **Skutečné nativní čtení relativní fáze:** jiná příprava s Q=34 pracuje
  pro oba počáteční bity. V čase 10 vznikne radiační slovo −rho právě při
  shodě dat s referencí; při neshodě vznikne −rho² nebo −rho⁴. Celý přístroj
  se pro všech 50 vstupů vrací po 210 ticích. Není zatím spojen se zapisovačem.
- **Přesné překážky:** ze starých osmi buněk #2352 může B pracovat jen na
  dvou; nový zapisovač nelze nativně připravit na původních lichých portech.
  Celosloupcová materiálová fáze je pro radiační řízení nečitelná bez
  reference, která tuto souměrnost celé přípravy poruší.
- **Ostrý pozitivní základ:** původních 30 zdrojů lze přesně a autonomně
  vložit do vyššího toru se společným statickým izolátorem Q=8. Tato cena
  je minimální v uvedené třídě. Úspěšná čtečka musí alespoň dočasně působit zpět.

**Plná uzávěra RF-READ-L1 zůstává otevřená.** Nová přímo dodaná příprava,
matematické čtení jejího archivu a samostatný nativní porovnávač nejsou
vydávány za jediný již složený přístroj.

## Čtení

- [Souhrnná studie](STUDIE.md): tvrzení, konstrukce, účty, hranice a další přesný cíl.
- [Autonomní zapisovač](native/PREPARED-RECEIVER.md): úplný stav a redukovaný důkaz.
- [Nezávislá důkazová oponentura](obstruction/PREHLED-F312.md).
- [Místní invarianty a optimální izolátor](obstruction/LOKALNI-TRIDY-A-IZOLATOR.md).
- [Čtecí důsledek sloupcové souměrnosti](control/GAUGE-AND-CONTROL.md).
- [Nativní porovnávač a navazující kontakt](control/NATIVE-PHASE-READER.md).
- [Oba počáteční bity porovnávače](control/INITIAL-BIT-ADDENDUM.md).
- [Původ a rozsah ověření](VERIFICATION.md).

## Ověření

Z tohoto adresáře, Python 3 a standardní knihovna, bez sítě:

```bash
python3 -B verify_all.py
```

Program spouští devět ověřovačů v oddělených procesech a porovnává přesné
výstupní bajty s uloženými výsledky. Kontroluje rovněž úplný manifest souborů.
S přepínačem `--search` navíc zopakuje dva konečné průzkumy původního
zdroje v odděleném dočasném adresáři; neúspěch těchto tříd není obecný zákaz.

Původní neúspěšný pomocný audit nového zapisovače je zachován zdrojovým
kódem a čistým popisem v `native/first-audit/`; není součástí kladných devíti
ověřovačů. Oprava neměnila H3 ani přípravu.

Všechny zdejší nové výpočty a oponentury vznikly v jedné relaci na Linuxu
x86_64. Nejde o veřejně předregistrovanou sondu, vnější vědeckou oponenturu
ani o splněnou dvouarchitekturní vědeckou bránu.
