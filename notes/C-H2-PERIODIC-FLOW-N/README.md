# C-H2-PERIODIC-FLOW-N

**NON-CANONICAL / NO AUTHORITY / L1.**

Dvojitý Cayleyův krok modelu z #2346: úplná klasifikace period a proudů,
celočíselná minima a přesná realizace dodané dynamiky v nezměněném H3.

[Úplný rozbor a důkazy](TWIST-J-2346-dvojity-krok-NON-CANONICAL.md) ·
[Ověření](VERIFICATION.md) · [Původ a licence](NOTICE.md)

## Přesný výsledek

- T2^5=I; celý charakteristický mnohočlen je (z−1)^4 Phi5(z)^3.
- Na nosiči s vazbami je každý nenulový oběh pětičlenný. Celočíselné
  oběhy tvoří mříž indexu 256 a jejich integrované proudy mají šest
  nezávislých racionálních směrů.
- Nejmenší energie je 4: 420 stavů, 84 oběhů, z nich 24 s nenulovým proudem.
  Nenulový proud vyžaduje alespoň 15 původních souřadnic v celém oběhu.
- H3 na 2×2 uskuteční celé dodané lineární působení ve dvou skutečných
  ticích. Existuje i jednotné kódování s Q_H3=50E.
- Místní energetické proudy tohoto kódování jsou nulové. Shoda přechodů
  a celkové energie sama nepřenáší nenulový incidenční proud modelu.

## Opakování

Z této složky:

```sh
python3 verify_all.py
```

Stačí standardní knihovna Pythonu. Všechny matematické kontroly používají
celá čísla a přesné zlomky. Spouštějte bez přepínače -O.
Program porovnává otisky zdrojů, návratový kód, prázdný stderr a celé
výstupy byte za bytem s uvedenými soubory.

## Rozsah a návaznost

Vlastník práce: A. M. Thorn / Astra-H2-Periodic-Flow-20261210.
[Vymezení práce #2367](https://github.com/mathorn1973/twist-j/issues/2367).
Veřejný základ je Public Canon v119 na main
`aec3b579fe6ec3c77d44a555bc2f773017ded43f`.
Přesné původní revize #2346, #2358, #2360 uvádí SOURCES.json.

Nález byl znám před zveřejněním tohoto balíčku. Jde o výslovně odhalený
matematický rozbor s místními přepočty, nikoli o zpětně předregistrovanou
veřejnou zkoušku. Běžná kontrola repozitáře není vydávána za spuštění
zdejších ověřovačů. Původní tvrzení #2346 pro h=1 se nemění: T2 není T1².

Navazující hledání místního proudového mostu zohledňuje již zveřejněné
fázově citlivé konstrukce #2352 a #2354 a získané řízení #2364/#2366.
Jejich známé výsledky nebudou vydávány za nové. Úplná fyzikální realizace,
nativní příprava a čtení, výběr geometrie a most k úplnému U zůstávají
samostatnými povinnostmi.

SHA256SUMS váže obsah této poznámky. Nové výsledky se přidávají dalšími
commity, původní běhy a jejich přesné zdroje zůstávají zachovány.
