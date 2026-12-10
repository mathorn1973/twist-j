# Vratný zápis směru: jeden společný kontaktní program

**NON-CANONICAL · podklad pro v120 · candidate-T / candidate-C.**

Zdrojová příprava a pravidlo H3 jsou připnuty na veřejný PR
[#2352](https://github.com/mathorn1973/twist-j/pull/2352), revizi
`1317209e2fa3a8165513d9910f866e9348dc09e6`.

## Výsledek a jeho přesná mez

Existuje **jeden pevný vratný kontaktní program**, který ze všech třiceti
slíbených příprav uloží znaménko jejich původního uzavřeného proudu do
skutečného dalšího opačného páru slov. Funguje i pro všech pět již obsazených
stavů tohoto páru. Nevolá stopu, normu, neznámou fázi ani vnější podmínku
`if current < 0` jako prováděnou operaci. Výběr větve skutečně uskutečňují
paritní stráže přijatého kontaktu.

Přístroj má v tomto **kontaktním modelu** 39 slov: původních 32 slov H3 a
sedm přidaných slov. Uchovává původní bit párování. Přidaný účet slov je 53;
úplný účet těchto 39 slov je 133, 213 nebo 213 podle materiálové rodiny.
Všechny původní souřadnice, původní bit a všechny pomocné souřadnice se na
konci přesně vrátí. Pouze archivní fáze se vratně přičte.

**To neuzavírá autonomní RF-READ-L1.** Program střídá celé původní kroky H3
s vybranými kontakty na pojmenovaných portech. Pořadí, přístup k portům a
oddělení pomocných registrů od následných H3 kroků jsou dodané zvenčí.
Není sestrojen větší pravidelný H3 torus, jehož nezměněný krok by tento
rozvrh sám uskutečnil. Účet 53 zahrnuje všechna přidaná datová slova;
nezahrnuje neodvozený fyzický nosič rozvrhu. Žádné tvrzení o minimálním
celém přístroji ani ceně autonomního řízení z něj neplyne.

## 1. Přijaté kontakty

Píšeme `O = Z[j]`, `1+j+j²+j³+j⁴ = 0`, `rho=j²`, `J=1+rho`,
`I=J^-1=-j-j²`, `Delta=1-rho`, `phi=-j²-j³`.

Kontakt `C(u,v)` odmítne při `u-v` mimo `2O`. Jinak s integrálními
`c=(u+v)/2`, `d=(u-v)/2` vrátí `(c+rho d,c-rho d)`. Každý kontakt zachová
součet, úplnou hermitovskou hodnotu a kladný účet
`q(x)=Tr(x conjugate(x))/2`; má `C^5=I` i na odmítnuté větvi. Dělení dvěma
v kódu probíhá až po ověření dělitelnosti všech čtyř koeficientů.

Pevný program je seznam adres dvojic. Samotné pravidlo tohoto kontaktu je
převzaté. Novým odvozením zde je konkrétní vratný zápis proudu. Kontakty
nepřepisují původní pravidlo H3; jejich vložení mezi kroky H3 je dodaná
operace širšího kontaktního modelu.

## 2. Brána řízená skutečnou nulou

Nechť řídicí slovo `P` je buď přesná nula, nebo liché slovo, a archiv je
opačný pár `(A,M)=(2j^m,-2j^m)`. Položme `T=C(P,A)`, `B=C(A,M)`.
Pevný časový seznam

```text
H_r = T, B^r, T^4, B^(5-r),  r=1,2,3,4
```

má deset dopředných kontaktů. Pro liché `P` se obě setkání s archivem
odmítnou a dvě otočení archivu se zruší. Pro `P=0` první `T` vytvoří
`(Delta j^m,Jj^m)`, takže prostřední `B^r` odmítne; `T^4` přesně obnoví
řídicí nulu a poslední otočení dá

```text
m -> m - 2r mod 5.
```

Řídicí port je v obou větvích přesně obnoven. Zápis tedy neznamená
nevratné vynulování kontrolního slova. `H_2` přičítá jednu fázi a `H_3`
ji odčítá; `H_4` přičítá dvě a `H_1` je odčítá.

## 3. Čistá zkouška jedné z pěti fází

Použijeme pevnou referenci `R=2` a pomocný port `P=j-j⁴`, pro který
`q(P)=5`. Na zdrojové dvojici `(D,Dm)=(2j^a,-2j^a)` nejprve dva kontakty
`C(R,D)` dají do `R` slovo

```text
X_a = (1+j⁴) + (1-j⁴)j^a.
```

Pět jeho zbytků modulo dva je různých, protože `O/2O` je těleso o 16
prvcích a `j` má řád pět. Kontakt `C(R,P)` přijme právě při `a=1`.
Tehdy `X_1=j+j⁴` a kontakt dá `(2j,0)`. Jinak port `P` zůstává
původním lichým slovem.

Označme tyto tři kontakty `W`. Jeho zkrácená inverze je
`C(R,P)^4, C(R,D)^3`, tedy sedm kontaktů. Předběžným otočením
zdrojového páru o `rho^s`, kde `s=3(1-b) mod 5`, se vybere libovolná
pevná fáze `b`. Po `W`, následné bráně `H_r`, a odvolání obou příprav
dostaneme pevné slovo

```text
K_(b,delta): (a,m) -> (a,m+delta [a=b]),
r=2delta mod 5.
```

Všechny ostatní porty jsou vrácené. Slovo má 20 kontaktů při `b=1` a
25 kontaktů pro ostatní `b`; při nulovém posunu se nepoužije. Tato
identita je zde znovu odvozena; podobná konstrukce vznikla již v
nekanonické práci Harmoniky o čistém fázovém zápisu.

Půjčená reference `R` není nové nezapočtené slovo: použijeme původní
`CLK(2,1)=2`. Na celé zdrojové orbitě je tato hodnota stálá a každá
brána ji vrací před dalším krokem H3.

## 4. Bit směru se čte ze skutečného mezistavu

Po prvním tiku každého připraveného transportního bloku jsou na řádku
CORR slova

```text
X = CORR(0,0) = J rho^k,
Y = CORR(1,0) = (-1)^p Delta rho^k.
```

Jeden skutečný kontakt `C(X,Y)` dává do druhého portu

```text
p=0: (1-rho²)rho^k,    liché slovo;
p=1: 0,               přesnou nulu.
```

V první větvi jsou střed a rozdíl `rho^k` a `rho^(k+1)`. Ve druhé
`rho^(k+1)` a `rho^k`. Rovnosti proto platí přesně v `O`, bez výpočtu
koeficientu proudu. Nula versus liché slovo již přímo řídí `H_r`.

Po dalším odvolání `C^4` je původní mezistav přesně obnoven. Není
vymazán ani bit, ani neznámá fáze, ani původní archivní obsah.

## 5. Jeden společný snímač všech mezistavů

Ke zdroji připojíme pomocný opačný pár `S=(2,-2)`, součtový pár
`A=(2,-2)` a výstupní pár `Z=(2j^m,-2j^m)`, vedle portu `P=j-j⁴`.

Po každém úplném kroku H3 se nachází `Y=CORR(1,0)` buď v nule, nebo
v lichém smíšeném slově. Pevné slovo `G` provede:

1. Přičti do fáze `S` jednu, je-li `Y` nula, pomocí `H_2`.
2. Proveď `C(X,Y)`.
3. Přičti do fáze `S` dvě, je-li nyní `Y` nula, pomocí `H_4`.
4. Proveď `C(X,Y)^4`.

Celkem jde o 25 kontaktů. Poslední tři slova jsou popisem účinku;
prováděný seznam obsahuje pouze výše odvozené pevné kontakty. Značka
`S` získá právě následující hodnoty:

| Druh řezu po H3 | Původní `Y` | `Y` po zkušebním C | Fáze S | Příspěvek |
|---|---|---|---:|---:|
| První smíšený řez bloku s p=0 | liché | liché | 0 | +1 |
| První smíšený řez bloku s p=1 | liché | nula | 2 | -1 |
| Připravený řez | nula | liché | 1 | 0 |
| Řez po aktivním B | nula | nula, C odmítne | 3 | 0 |

Připravený řez má `X=2rho^k`, a proto `C(X,0)` dává druhý port
`Delta rho^k`, který je lichý. Po aktivním B je `X` liché, takže
kontakt s nulou odmítne. Tím je tabulka odvozena z přesných stavů
zdrojového děje.

Brány `K_(0,1)` a `K_(2,4)` nyní zapíší do páru `A` hodnoty +1 a -1.
Pak se `G` odvolá 25 kontakty. **Celý snímač má 100 kontaktů a přesně
vrací zdroj i `S`**; mění pouze součtovou archivní fázi. Každý blok
původního děje je započten právě jednou a se správným bitovým znaménkem.

## 6. Společný horizont 84 a výstup

Nejmenší úplné zdrojové periody jsou 14, 12 a 12. Číslo 84 je jejich
společný násobek. První pevná část programu opakuje 84krát
`jeden krok H3, jeden snímač`. Zdroj se vrátí a celočíselný součet
zaznamenaných blokových znamének nabude:

| Materiál | Počet celých oběhů | Součet pro kladný proud | Pro záporný proud |
|---|---:|---:|---:|
| 1 | 6 | +6 | -6 |
| J² | 7 | +7 | -7 |
| J^-2 | 7 | +21 | -21 |

Každý takový příspěvek odpovídá přesně pěti jednotkám původního proudu
Q na každém kladném vodorovném řezu. Ověřovač počítá také skutečné
změny `q` na všech těchto kontaktech a kontroluje rovnost obou výpočtů.

Modulo pět leží kladné součty v `{1,2}` a záporné v `{3,4}`. Dvě
pevné brány `K_(3,1)` a `K_(4,1)` proto přičtou do výstupní fáze jednu
právě pro záporný proud. Žádný odhad či znaménková podmínka se neprovádí
jako součást kroku přístroje.

Druhá část znovu provede 84 původních kroků H3, tentokrát se snímačem
s opačnými posuny součtového páru. Zdroj prochází stejným oběhem a
všechny součtové příspěvky se zruší. Výsledný účinek je

```text
(source(d,k), p, P, S_0, A_0, Z_m)
    -> (source(d,k), p, P, S_0, A_0, Z_(m+n)),
n = 1 pro záporný proud, jinak 0;  m+n modulo pět.
```

Program je pro všech 150 kombinací `d,k,p,m` doslova stejný. Používá
168 kroků H3 a 16850 dalších kontaktů. Žádná vstupní značka materiálu
není argumentem běžícího programu. Znalost rodiny vstupuje pouze do
matematické záruky, že slíbená příprava patří k některé ze tří rodin.

## 7. Účty, paměť a zpětné působení

Sedm přidaných slov tvoří port s účtem 5 a tři opačné páry s účtem
16 na každý pár. Jejich součet je `P`, hermitovská hodnota `26+phi`
a kladný účet 53. Původní `CLK(2,1)=2` je již součástí 32slovového
zdroje; nenavyšuje se počet slov ani jeho účet.

| Materiál | Úplná hermitovská hodnota 39 slov | Účet Q |
|---|---|---:|
| 1 | `66+phi` | 133 |
| J² | `130-47phi` | 213 |
| J^-2 | `82+49phi` | 213 |

Materiálový lineární součet zůstává nula. Radiační lineární součet je
`P=j-j⁴`. Všechna přidaná slova jsou v radiačním sektoru a všechny
další kontakty působí uvnitř tohoto sektoru. **Oba lineární účty,
celé H a celé Q platí při každém primitivním kontaktu a B události**,
nikoli jen na konci.

Čtení má skutečné zpětné působení: původní slova se během snímání
mění a účet samotných 32 zdrojových slov se v ověřených případech
odchýlí od své počáteční hodnoty až o přesně 5. Zbytek nese opačnou
kompenzaci. Před dalším zdrojovým krokem jsou všechna zdrojová slova
vrácena. Zpráva proto netvrdí nepřítomnost mezilehlého působení.

Archiv se nepřepisuje: `m -> m+n` je permutace všech pěti obsazení.
Jeho starý obsah lze přesně obnovit. Na slíbeném úplném nosiči dává
pět použití přístroje identitu. Ověřovač navíc provádí doslovnou
inverzi celého kontaktního seznamu na všech třiceti zdrojových
přípravách s původně prázdným archivem.

V samotných připravených archivních fázích jsou jednotlivé normy
stále stejné. Pro původně prázdný archiv lze vložit pěti-kontaktní
vratný čtecí puls `C(R,Z)^5`. Po jeho druhém kontaktu má reference
`q(R)=8` při kladném proudu a `q(R)=3` při záporném. Po pátém
kontaktu se celý pár vrátí. To je skutečný místní stavový rozdíl
s přesnou kompenzací, nikoli odvození fyzikálního měření normy.

## 8. Přesná překážka samotnému normovému odečtu

Na původním 32slovovém nosiči porovnejme stejné `d,k` a oba počáteční
bity. V připravených řezech a po aktivním B jsou všechna slova
stejná. V prvním smíšeném řezu se liší pouze znaménka CORR na
lichých `x`: `Delta rho^k` se mění na svůj opak. Aktivní fáze,
délky bloků a pořadí B značek jsou stejné; bity zůstávají opačné.

Proto je v každém pojmenovaném slotu a v každém čase stejná celá
historie `h`, `q`, zbytku modulo `2O` i zbytku modulo `1-j`.
Poslední tvrzení používá `Delta` dělitelné `1-j`. Proud má přesto
opačné znaménko.

**Žádná funkce těchto úplných historií bez přístupu k bitu nebo další
orientované vazbě nemůže určit směr pro oba počáteční bity.** Jde
o přesnou informační překážku zvolenému redukovanému čtení. Nejde
o zákaz všech myslitelných přidaných přístrojů H3. Kontaktní snímač
výše se této překážce vyhne skutečným smícháním přesných slov s
fundovanou referencí.

## 9. Co stále chybí pro autonomní RF-READ-L1

H3 má pevnou mřížku, čtyři role slov, vlastní párování a stejnou
střídající se posloupnost C/B. Zde se například kontaktuje původní
CLK s CORR a s přidanými porty podle zvláštního seznamu. Takový
kontakt není doslovnou hranou původního přenosu H3. Samotná shoda
algebry kontaktu neuskutečňuje jeho prostorové připojení.

Přesný zbývající konstrukční úkol je vložit těchto 39 proměnných,
rozvrh a připojení do jednoho většího nosiče s nezměněným nativním
krokem, započítat jeho další zásobu, doložit úplný návrat všech
pomocných částí a udržení či předání záznamu. Žádný takový výsledek
tato zpráva nepředstírá. Ani omezený zákaz normového čtení nedokazuje
neexistenci této širší konstrukce.

## 10. Kratší přístroje při předem známém materiálu

Samostatný `verify_detector.py` realizuje stejný vratný zápis na
37 slovech, s pěti přidanými slovy a přidaným účtem 37. Nejprve
zapíše fázi `b_d(k)`, kde negativní množiny při p=0 jsou `{1,3}`,
`{0,4}`, `{2}`. Z prvního skutečného mezistavu pomocí nulového
snímače přičte `p`, a zkouškou fáze jedna zapíše XOR do výstupu.
Pomocné zápisy odvolá a zdroj vrátí zbývajícími dopřednými tiky.

| Předem zvolený materiál | Kontakty navíc | Dopřední kroky H3 | Q všech 37 slov |
|---|---:|---:|---:|
| 1 | 135 | 14 | 117 |
| J² | 145 | 12 | 197 |
| J^-2 | 95 | 12 | 197 |

Jde o tři předem zvolené programy, nikoli o jeden obecný snímač.
Autonomní časování není odvozeno ani zde. Počet kontaktů ani zásoba
nejsou vydávány za minimum.

## 11. Co bylo skutečně ověřeno

- **Přečteno:** `core.py`, `reference.py`, `README.md`,
  `PROOF-REFERENCE.md` z připnutého PR2352; platné relevantní
  kontaktní definice veřejného Canonu; starší nekanonický návrh
  Harmoniky jako inspirace pro čistou fázovou bránu.
- **Napsáno a spuštěno:** vlastní celočíselná implementace H3 a
  kontaktů v `verify_detector.py`, společný program
  `verify_universal_detector.py`. Pythonová standardní knihovna,
  oba běhy exit 0, bez chybového výstupu.
- **Přepočteno:** všech 150 případů každé konstrukce; účty a
  inverze každého odlišného lokálního kontaktu, úplné stavy na
  hranicích, původní kontaktní proud, správný zápis do všech pěti
  obsazených archivů, skutečná zpětná změna zdroje, čtecí puls;
  30 doslovných globálních inverzí společného programu.
- **Neověřeno/neodvozeno:** autonomní H3 uskutečnění rozvrhu,
  nativní příprava a obnova celé zásoby, cena řadiče, globální
  minimum, fyzikální výskyt či kalibrace. Toto je kontrola v
  jedné relaci na jedné architektuře, nikoli vnější oponentura.

Reprodukce společného programu ze stejného adresáře:

```bash
python3 verify_universal_detector.py > universal-results.json
```

Společný audit: `PASS`, 150 případů; 245 odlišných dvojic kontaktu a
115 odlišných čtyřslovových stavů H3 mělo přesně prověřené místní
inverze a účty. Otisk úplného pevného programu je
`339e917c43a1179530378867dbacc8364c8eaa255ac611a7dcff009431104a71`.
Souhrnný otisk jednotlivých primitivních průchodů je
`91bfbd482be18a28bcd56e22aa1310dd4c2875de4a5c0589fd1f6fc484f8646e`.

Kratší audit: `PASS`, 150 případů. Souhrnný otisk průchodů je
`4b82f54f5d03d84a5fee4a3b49bb2e706eebaabb365438d962719065908d4e4e`.
Úplné údaje včetně počtů přijatých a odmítnutých kontaktů,
zpětného působení a přidaných účtů přenosu jsou v přiložených
deterministických výstupech obou ověřovačů.
