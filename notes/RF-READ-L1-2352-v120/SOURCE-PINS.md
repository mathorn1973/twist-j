# Zdrojové revize a ověření doručeného balíku

**NON-CANONICAL.**

## Převzatý zdroj

Veřejná revize: `1317209e2fa3a8165513d9910f866e9348dc09e6`.
Zdroj: https://github.com/mathorn1973/twist-j/tree/1317209e2fa3a8165513d9910f866e9348dc09e6/probes/P-H3-REFERENCE-CIRCULATION-2

- `core.py`: Git blob `f999767169582e88e1a3053b256bd07409da3082`, SHA-256 `72e6bda7a614db95d0e8e6af749be5f2ce0625bec7ab08b6f3c76fb76d095199`, 6208 bajtů.
- `source/LICENSE`: Git blob `261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64`; původní Apache-2.0 licence.
- `source/authority.json`: živě načtené veřejné piny a výsledky kontrol.

## Nové přepočty

Samostatný `overeni_2352.py` byl jednou spuštěn po sestavení z prvního ověřovače. Všechna původní výstupní pole se přesně shodují s `native-detector/universal-results.json`. Navíc samostatně přepočítal 30 celých nativních period a oba harmonické vzorce; jejich výsledky souhlasí s druhým pěti-souřadnicovým programem.

Dva samostatně napsané detektory mají po zmrazení druhého kódu a výsledků shodu všech 150 uložených konečných výsledků a všech 17 018 příkazů. Srovnání se nevydává za porovnání všech primitivních přepisů obou programů. Podrobnosti jsou v `phase-audit/COMPARISON-UNIVERSAL.json`.

Čtyřsouřadnicový samostatný ověřovač nepoužívá převzatý `core.py`; ten slouží pouze k následné kontrole původní dynamiky. Nový kód počítá pouze celými čísly a neprovádí síťové operace.

Všechny zdrojové soubory Pythonu se úspěšně načetly syntakticky. Všechny původní zmrazené otisky byly po zabalení znovu ověřeny. Zpráva odlišuje konečné výpočty od všeobecných důkazů a dodané kontaktní řízení od nedoloženého autonomního H3.
