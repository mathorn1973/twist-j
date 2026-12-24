# C-H2-PERIODIC-FLOW-N

**NON-CANONICAL / NO AUTHORITY / L1.**

Dvojitý Cayleyův krok modelu z #2346: úplná klasifikace period a proudů,
celočíselná minima, nativní proudový nosič a důkaz překážky pozitivního
místního energetického čtení v přesně vymezené lineární třídě.

## Nový výsledek: celé proudové čtení z původního H3

**Šest skutečných skalárních proudů na jednom H3 toru 4×4 určuje všech
šedesát položek integrovaného modelového toku.** Úplný aparát má 64 slov
v O=Z[j] a jeden párovací bit; dva skutečné tiky uskuteční celý dodaný
dvanáctirozměrný krok T a nenulový úplný stav se vrátí po deseti ticích.

Pro tři celočíselné amplitudy g0,g1,g2 nese každý pár i<j dva kruhy
s amplitudami (Jg_i,g_j) a (−jg_i,g_j). Jejich šest skutečných proudů
označme I. Společný celočíselný kód g=4Lx a pevná celočíselná matice N
velikosti 60×6 splňují přesně

\[
F(x)=\frac1{400}N I(g).
\]

Identita je ověřena na všech 78 koeficientech každé kvadratické složky,
včetně skutečného nativního průběhu bázových příprav. Matice N má hodnost
šest; jeden její vypsaný minor má determinant −500. Čtení se znaménky
a příprava jsou dodané podle cílového modelu.

| Modelová příprava | E | Úplný nativní účet Q | Šest skutečných proudů I |
| --- | ---: | ---: | --- |
| Původní uživatelův svědek | 12 | 720 | (−200,200,0,0,0,0) |
| Nejmenší proudící svědek | 4 | 432 | (0,−100,0,−100,0,100) |

První řádek původního modelového toku vychází přesně
(1,−3/2,1,−3/2,1,0,0,0,0,0). Celý tok má nulové řádkové i sloupcové
součty. [Konstrukce, celý účet, odečet a hranice výsledku](CURRENT-BRIDGE.md).

### Důkaz hranice pozitivního místního čtení

Pro libovolný konečný sudý torus platí tato překážka: pokud je příprava
pevná afinní mapa celé invariantní mříže, každý C přijímá, každá skutečná
akce B je identita a dva tiky odpovídají T, pak **ani jednu nenulovou
modelovou energii ell(x)²/2 nelze vyjádřit pevným nezáporným součtem
skutečných slovních účtů q**. Dovoleno je i odečtení pevných přípravných
energií. Důkaz platí pro všechny konečné rozměry; není výsledkem výběru
několika velikostí.

Dvoutikový transport připouští nad K jen dvě ze čtyř potřebných Galoisových
větví. Nenulový slovní obraz s racionální hodností jedna potřebuje všechny
čtyři. Pozitivita případného rozkladu ell² nutí právě takovou hodnost,
což dává spor. Racionální přepis nativního operátoru přitom obsahuje všechny
sdružené kořeny; důkaz tyto dvě úrovně nezaměňuje.
[Úplné předpoklady a důkaz](THEOREM-LINEAR-LOCAL-ENERGY.md).

Věta nevylučuje aktivní B, datově závislé odmítání C, nelineární přípravu
či přístroj ani jiný časový blok. Přesně určuje, proč pouhé zvětšování
této průchozí lineární soustavy místní energetický most nedoplní.

### Ostré nativní minimum v nulově součtovém čtyřkruhu

Na úplném toru 2×4, s jedním obsazeným čtyřmístným kruhem CLK, nulovým
materiálem a nulovým součtem čtyř slov, je nejmenší účet nenulové
oběhové cirkulace **Q=16**. Svědek (2,0,−2,0) má periodu deset a skalární
proud 25 na každém ze čtyř spojů.

Pro vždy přijímající tříamplitudovou rodinu je minimum dokázáno
algebraicky. Úplný konečný přepočet do Q=16 navíc zachovává všechny
původní odmítací podmínky: 71 131 polí při bitu nula, tedy 142 262 úplných
stavů, tvoří 62 621 oběhů délky dva a 1 702 oběhů délky deset.
Pod Q=16 mají všechny nulový Hermitovský i skalární integrovaný proud.
Při Q=16 proudí Hermitovský účet v šestnácti obězích a skalární účet
v osmi z nich. Výčet má stav candidate-C.

[Algebraická klasifikace kruhu](NATIVE-RING-MINIMUM.md) ·
[Úplný výčet s odmítanými kontakty](GUARDED-RING-MINIMUM.md).
Minimum není tvrzeno pro všechny H3 aparáty. Šest kruhů proudového mostu
je minimum pouze v třídě samostatných čtyřkruhů, jednoho skalárního
proudu z každého a pevného lineárního čtení. Úplný Hermitovský proud
obsahuje dvě racionální složky a umožňuje jinou, tříkruhovou četbu.

## Zachovaný původní výsledek

- T2^5=I; celý charakteristický mnohočlen je (z−1)^4 Phi5(z)^3.
- Na nosiči s vazbami je každý nenulový oběh pětičlenný. Celočíselné
  oběhy tvoří mříž indexu 256 a jejich integrované proudy mají šest
  nezávislých racionálních směrů.
- Na nosiči s vazbami je nejmenší energie 4: 420 stavů, 84 oběhů, z nich 24 s nenulovým proudem.
  Nenulový proud vyžaduje alespoň 15 původních souřadnic v celém oběhu.
- H3 na 2×2 uskuteční celé dodané lineární působení ve dvou skutečných
  ticích. Existuje i jednotné kódování s Q_H3=50E.
- Integrované místní energetické proudy tohoto staršího kódování jsou
  nulové. Nové šestikruhové kódování dodá proudové čtení, ale jednotný
  poměr Q/E nezachovává: oba výše uvedené příklady mají poměry 60 a 108.

[Původní úplný rozbor a důkazy](TWIST-J-2346-dvojity-krok-NON-CANONICAL.md).

## Opakování

Z této složky:

```sh
python3 -B verify_all.py
python3 -B verify_continuation.py
```

Stačí standardní knihovna Pythonu. Všechny matematické kontroly používají
celá čísla a přesné zlomky. Spouštějte bez přepínače -O.
První program spouští čtyři původní přepočty, druhý pět nových.
Porovnávají otisky všech potřebných zdrojů, návratový kód, prázdný stderr
a celé výstupy byte za bytem. Rozsah běhů a jejich postavení uvádějí
[původní záznam](VERIFICATION.md) a
[záznam pokračování](VERIFICATION-CONTINUATION.md).
Podrobné nativní řezy obou svědků lze vypsat přepínačem
`python3 -B verify_current_bridge.py --full`.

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

Proudový most zohledňuje již zveřejněné fázově citlivé konstrukce #2352
a #2354 a získané řízení #2364/#2366. Základní dvoutiková antiperioda
a proud 25 jsou předchozí výsledky #2352. Nové jsou úplný odečet N,
důkaz překážky pozitivní místní energie a rozšířený výčet minima.
Přesné navazující revize uvádí CONTINUATION-SOURCES.json.

Původní povinnosti z #2358 a #2360 zůstávají zachovány: úplný návrat
musí zahrnovat veškeré reference, uložená slova i párovací bit. Zde se
tak vrací všech 64 slov. Tím ještě není zajištěna nativní příprava
a čtení, místní energetické ztotožnění, výběr geometrie ani most
k úplnému U. Fyzikální realizace zůstává otevřená.

Další přesný cíl je sestavit rodinu, která využije aktivní B nebo
původní odmítací podmínku C a zachová přitom celé stavové i místní
energetické rovnosti. #2354 už ukazuje skutečný obousměrný vliv přes B,
ale jeho doložené periody 14 a 12 nedodávají zde požadovaný dvoutikový
krok. Takové hodiny a všechny jejich zásoby bude nutné započítat.

SHA256SUMS váže obsah této poznámky. Nové výsledky se přidávají dalšími
commity, původní běhy a jejich přesné zdroje zůstávají zachovány.

[Původ a licence](NOTICE.md).
