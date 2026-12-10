# TWIST-J #2352: harmonický odečet a vratný záznam

**NON-CANONICAL · podklad pro v120.**

Hlavní zpráva: [TWIST-J-2352-RF-READ-L1-v120.md](TWIST-J-2352-RF-READ-L1-v120.md).

Zobecnění harmonického odečtu je ověřené na všech třiceti původních přípravách. Jeden společný vratný kontaktní program zapisuje směr do všech pěti obsazení výstupu. Obsahuje 39 algebraických slov, přidává účet 53 a provádí 168 původních H3 kroků a 16 850 vložených kontaktů. Nosič a provedení rozvrhu nejsou autonomně odvozené; RF-READ-L1 zůstává otevřené. Přesná překážka je dokázána pro pasivní normové čtení a pro původní liché B porty.

## Nejkratší reprodukce

Soubor `overeni_2352.py` je samostatný. Stačí Python 3 a standardní knihovna, bez sítě a dalších vstupních souborů:

```bash
python3 overeni_2352.py > VYSLEDKY-nove.json
```

Očekávaný výstup je `VYSLEDKY.json`. Na konci má stav PASS a obsahuje všech 30 původních příprav a 150 případů paměti. Celé bajty lze porovnat běžným souborovým porovnáním.

## Oddělené kontroly

Příkazy z kořene tohoto balíku; použité výstupní názvy nepřepisují uložené výsledky:

```bash
python3 phase-audit/verify_phase.py > phase-nove.json
python3 phase-audit/universal_reader_verify.py > reader-nezavisly-novy.json
python3 phase-audit/compare_source.py > srovnani-zdroje-nove.json
python3 phase-audit/compare_universal.py > srovnani-detektoru-nove.json
python3 obstruction/check_obstruction.py > prekazky-nove.json
```

Program `compare_universal.py` srovnává uložené výstupy a jeden skutečně sestavený seznam příkazů. Neprovádí znovu všech 150 pokusů. Předem kontroluje zachované otisky vlastní druhé implementace, výsledků a zprávy.

## Obsah

- `overeni_2352.py`, `VYSLEDKY.json`: samostatný hlavní ověřovač a skutečný výstup.
- `phase-audit/`: odlišná aritmetika v pěti souřadnicích, kontrola fází, druhý detektor, výsledky a následná srovnání.
- `native-detector/`: první čtyřsouřadnicová aritmetika, společný detektor, kratší nastavené varianty, jejich výsledky a konstrukční důkaz.
- `obstruction/`: nezávislý důkaz a kód překážek.
- `source/`: přesná veřejná zdrojová aritmetika, její licence a záznam ověření veřejné autority.
- `SOURCE-PINS.md`, `SHA256SUMS`: původ a otisky souborů.

Všechny nové výpočty proběhly v jedné relaci na jedné architektuře. Balík nepředstírá vnější oponenturu, veřejnou předregistraci ani přijetí do Kánonu. Tento adresář obsahuje vlastní nekanonickou poznámku navazující na zdroj #2352.
