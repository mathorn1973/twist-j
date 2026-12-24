# Záznam ověření

**NON-CANONICAL · 10. prosince 2026**

Místní průzkumné ověření již známého výsledku. Nejde o předem zaregistrovanou veřejnou bránu ani o fyzikální pokus.

Prostředí: Linux, x86_64, CPython 3.12.16. Všechny čtyři běhy skončily s návratovým kódem 0 a prázdným stderr.

| Program | Přesný výstup | Bytů |
|---|---|---:|
| verify_periodic_flows.py | verify_periodic_flows.txt | 3701 |
| verify_minimum.py | verify_minimum.txt | 3186 |
| verify_native_bridge.py | verify_native_bridge.txt | 16954 |
| verify_metric_countercheck.py | verify_metric_countercheck.txt | 657 |

## Příkazy

    python3 verify_all.py

Program verify_all.py porovnává otisk každého zdroje, návratový kód, prázdný stderr a celý výstup byte za bytem s uloženým výstupem. Vstupní matice všech tří hlavních implementací byly navíc porovnány s přesným přepisem veřejného výstupu #2346.

## Otisky jednotlivých běhů

### verify_periodic_flows.py

Zdroj SHA-256: 4c2057c2169734da6c39e7a1ad9a99249e89ab723ae86125f2f798994c6c381d

Výstup SHA-256: fae78df8a603e7b2578a123a90a21189f82349f15804edbb7a0f5a9c502bbba3

### verify_minimum.py

Zdroj SHA-256: 0958a6f42dd0295d4cefc02cbb122ecbdf421b19c2b6e50a06b96c6d9011975b

Výstup SHA-256: b7222c60115d984fd97ee4e92c5c1445b411c04f4c2580b226a301b53c71224b

### verify_native_bridge.py

Zdroj SHA-256: 976be8d0b8879048dfe8075309c30a2c57994a61422b48532a454f69cf266de8

Výstup SHA-256: 288aefa48121fe372ae6b2c04ec0a34e874adf4441827ab66b9ed78e6f4d654d

### verify_metric_countercheck.py

Zdroj SHA-256: 76ed48fa136ee221debb5a70db5663efa9225160ff7bdddc353f0ef79fb6bcb2

Výstup SHA-256: 9b165cf09a7ba50d393f32cc52ebe110a2c313d11f064cddaca98899ae0a4f94

## Další vlastní kontrola

Hlavní výpočet v oddělené implementaci se SymPy 1.14.0 potvrdil charakteristické mnohočleny, ortogonalitu, pátou mocninu, původní oběh a celý jeho tok. Přiložené ověřovače SymPy nevyžadují. Metrický most byl odvozen samostatně a poté znovu přepočten dvěma pomocníky; přiložená zvláštní kontrola ověřuje celou mřížovou bázi.

Nezávisle napsaný H3 byl po vlastním výpočtu porovnán s přesným veřejným core.py na 170 úplných ticích. Shodovaly se celé stavy po C i B, bit, větve, jednotlivé proudy, účty a inverze. Toto srovnání původní implementace je doplňkovou kontrolou; veřejný zdroj není závislostí přiloženého programu.

Samostatné psaní a kontrola v jedné relaci nejsou vnějším vědeckým přijetím ani formální dvouarchitekturní reprodukcí. Úplná nová fyzikální realizace místního toku zůstává otevřená.
