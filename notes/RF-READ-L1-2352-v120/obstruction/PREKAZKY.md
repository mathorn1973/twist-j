# Přesné meze nativní čtečky směru proudu

**NON-CANONICAL · pracovní podklad pro v120 · candidate-T / candidate-C.**

Zdroj: [TWIST-J #2352](https://github.com/mathorn1973/twist-j/pull/2352),
revize `1317209e2fa3a8165513d9910f866e9348dc09e6`, zejména
`probes/P-H3-REFERENCE-CIRCULATION-2/{core.py,reference.py,PROOF-REFERENCE.md}`.
RF-READ-L1 je ve zdroji pojmenovaná otevřená povinnost, nikoli již uzavřená
třída všech přípustných přístrojů. Následující zákazy proto vždy uvádějí třídu,
na kterou platí. Žádný se nevydává za obecný zákaz RF-READ-L1.

## 1. Nulovost zbytků obou místních mezer je nativní invariant

Položme `O = Z[j]`, `lambda = 1-j`, `rho=j^2` a `J=1+rho`.
Označme zbytek v `O/(lambda) = F5` jako `res`. Pak

```text
res(rho)=1, res(J)=2, res(J^-1)=3, res(h(J))=4.
```

Pro místní čtveřici `(a,b,c,e)` definujme **nepůlené** mezery

```text
D = a-b, F = c-e.
```

Použití nepůlených mezer dovoluje formulovat invariant i tehdy, když
paritní podmínka kontakt B vůbec nepustí.

**Věta.** V libovolném konečném H3 toru, při libovolných celočíselných
počátečních slovech a po libovolném počtu nativních tiků, zůstává na každém
pevném místě zachována dvojice pravdivostních hodnot

```text
(res(D)=0, res(F)=0).
```

**Důkaz.** Přijatý kontakt C mění první slovo o
`(rho-1)(a-b)/2` a druhé o opačnou hodnotu. Půlená mezera je v O a
`rho-1` je násobek lambda. Každý jednotlivý adresovaný slot tedy zachovává
svůj zbytek modulo lambda. Odmítnutý kontakt je identita. Proto fáze C
zachovává oba zbytky D,F.

V přijaté větvi B jsou změny mezer přesně
`(D,F) -> (JD,J^-1 F)`, případně `(J^-1 D,JF)`.
Násobí se jednotkami se zbytky 2 a 3. Nulovost se nemění. Odmítnutá
větev je opět identita. Indukce platí pro každé místo samostatně. □

**Důsledek: dvě trvale němé třídy.** Jestliže je právě jeden z obou
zbytků nulový, nemůže B na daném místě nikdy přijmout. Na přijatelném
paritním řezu platí `d=D/2`, `f=F/2`. Komplexní sdružení zachovává
zbytek, takže `res(h(z))=res(z)^2`. Resonance by vyžadovala

```text
res(f)^2 = 4 res(d)^2   nebo   res(d)^2 = 4 res(f)^2.
```

Při právě jednom nulovém zbytku je to spor v F5. □

### Důsledek pro připojení čtečky k PR #2352

Na každé původní buňce s lichým `x` je počáteční radiační mezera nulová:
`CLK=CORR=0`. Materiálová mezera je `D=2d`, kde
`d=1,J^2,J^-2` má zbytek `1,4,4`, tedy nenulový.
**B na všech těchto původních lichých buňkách zůstane navždy nečinné.**

To platí i při rozšíření toru z `4×2` na `4×4`, `4×6` nebo jiný sudý
rozměr a při libovolném doplnění nových slov, pokud se původní počáteční
sloty zachovají a dál působí právě původní H3 zákon. Nové sousedy mohou
kontaktovat C; C však nemění jejich zbytky. Žádná velikost společné
zásoby tuto konkrétní překážku neodstraní.

V těchto sloupcích proto nelze místním B přenést fázi původního CORR
do vertikálních MAT/CLK drah. Pokud přístroj získává fázi jen tímto
rozhraním, nedostane ji vůbec. Zbývají jiné porty, změna přípravy či
samostatně doložené operace. Zejména přísné nativní C/B rozšíření
nesmí být zaměněno s přepsáním původního lichého materiálu na jiný zbytek.

Tento invariant dává pevnou část **rozmístění možných vazeb**: místa
se smíšenou nulovostí nemohou nikdy převádět děj mezi materiálovým a
radiačním párem. Na nových místech lze od začátku připravit jinou
dvojici zbytků. Takové přijímače, přenos přes původní sudé vrcholy ani
získání párovacího bitu z jiného nativního děje věta nevylučuje.

### Co musí překonat malý nástavec `4×4` nebo `4×6`

Původní CORR se přenáší pouze vodorovně, v řádku `y=0`. Přidané řádky
nepřipojí k tomuto vodiči nový C kontakt: vertikálně se přenášejí jen
MAT a CLK. K přenesení fáze z původního CORR do přidaných řádků tedy
musí nejprve dojít k místnímu B, které tuto informaci předá vertikální
dráze. V původních lichých sloupcích je takový B zakázán výše dokázaným
invariantem. Přirozená zbývající cesta vede přes sudé vrcholy.

Sudé vrcholy však již vykonávají právě ty B změny, které nastavují
čekací tiky a směr původního proudu. Jejich kontaktování novým CLK
nebo MAT je skutečné zpětné působení, které musí nový přístroj popsat.
Pouhá tabulka proudu původního izolovaného zdroje není tabulkou proudu
po tomto zásahu. Lze měřit původně připravenou třídu, ale potom je nutné
prokázat její převod do paměti na úplném spojeném nosiči.

Rozšířením výšky se navíc změní nativní párování: hrana původního toru
`y=1 -> y=0` se při lichém párování rozpojí do hran k přidaným řádkům.
Pevné vykonání původního `4×2` kroku F a poté zvoleného kontaktu mezi
CORR a dalším pracovním slotem není totožné s jedním nebo několika
tiky rozšířeného H3. Je nutné doložit skutečné adresy, současné
kontakty na ostatních drahách, návrat pomocných slov, zachycení
značky před reciprokým B a konkrétní čtecí okno.

Na `4×4` se účtuje všech 64 slov a bit, na `4×6` všech 96 slov a bit.
Nula v některém slově má nulové Q, ale stále je součástí úplného stavu
a nativního párování. Počet kontaktů v externě daném slově není bez
další konstrukce počet tiků ani počet stavů autonomního řadiče.

## 2. Normové dějiny nerozliší opačné proudy

Na původním `4×2` nosiči nechť R obrací souřadnice
`(x,y)->(-x,-y)` modulo rozměry. Pro `ny=2` obracení y ponechává oba
řádky na místě; pouze obrací orientaci párování. Symetrie C při výměně
jeho dvou vstupů a místnost B dávají pro úplný nativní krok U vztah

```text
U(R field,1-p) = (R field_next, p),
```

kde `U(field,p)=(field_next,1-p)`.
Párování začínající v paritě p se při obrácení orientace převádí na
opačnou paritu. Rovnost platí pro libovolné pole, nikoli jen pro rodinu
PR #2352. Každé počáteční pole `seed(d,k)` je pod R stejné.

**Věta pro uvedených třicet příprav.** Při stejných d,k a opačných
počátečních bitech mají obě trajektorie ve stejně očíslovaných řezech
C i B:

- shodná celá slova na obou vrcholových sloupcích `x=0,2`;
- na lichých sloupcích shodná všechna slova kromě CORR, který má opačné
  znaménko;
- shodné hodnoty h a q každého jednotlivého slotu;
- shodné místní značky B a jejich časování;
- opačné nenulové integrované proudy.

**Důkaz.** Na připravených řezech mají lichá CORR hodnotu nula. Po prvním
C v bloku je řádek CORR

```text
(J rho^k, (-1)^p (1-rho)rho^k,
 -J rho^k, -(-1)^p (1-rho)rho^k).
```

B v tomto řezu odmítá. Opačný bit tedy mění jen obě lichá znaménka.
Druhý C vrátí připravený tvar s fází `k+1`, nezávisle na bitu.
Případný B mění pouze dvě vrcholové buňky a jeho podmínky závisejí na
d a fázi, nikoli na bitu. Ve vloženém čekacím tiku C pole nemění a B
jeho vrcholové změny vrací. Obě větve tedy mají totožnou délku bloku a
současně přepnou nebo nepřepnou připravený bit. Indukce proběhne přes
celou přesnou periodu i všechny její opakované návraty. h a q jsou sudé
funkce každého slova. Proud pod R mění orientaci, a tedy znaménko. □

**Přesný zákaz.** Žádný pasivní čteč, který má k dispozici libovolně
dlouhou historii všech místních h/q, všech B značek, a dokonce všech
celých slov obou vrcholových sloupců, nerozliší všech třicet směrů.
Každý pár se stejnými d,k dodává čteči totožná data a požaduje opačné
odpovědi. Ani neomezená vnější paměť mu chybějící rozdíl nedodá.
Omezení přístupu k párovacímu bitu a orientovaným hranám je součástí
této věty.

Tento výsledek odlišuje harmonickou klasifikaci známého `(d,k,p)`
od nativního měření. Nový aktivní kontakt s orientovanou referencí
může založit jiné čtení; jeho účty a zpětné působení však musí být
součástí nové konstrukce.

## 3. Proč snadná místní spoušť ještě není připojený přístroj

Položme `B=1-rho`, `r=rho^s`, `I=J^-1`. Na hypotetickém lichém
portu připravme materiálovou mezeru `I B r` a CLK `B r`.
Pro příchozí `CORR=+B r` je `f=0` a B odmítne.
Pro `CORR=-B r` je `f=B r` a první větev B přijme, protože
`h(B r)=h(J)h(I B r)`. Jiná fáze `rho^k`, `k!=s`, odmítne už na
paritě: nenulové zbytky `B rho^k` v `O/2O=F16` jsou různé.

Jde tedy o přesnou nativní místní spoušť pro jednu fázi a znaménko.
Jenže její materiálová mezera je nulová modulo lambda, zatímco
materiálová mezera původního lichého portu je nenulová. Věta 1 zakazuje
vyrobit takové osazení právě na tomto původním portu jakýmkoli počtem
nativních tiků, i s další zásobou. Přepsání těchto slov by bylo novou
přípravou.

Navíc samotný B je involuce. V dalším tiku se záznam smaže, jestliže
C mezitím všechny změněné drahy odmítne. Pro převedení značky do paměti
je nutný skutečný únik změny: alespoň jeden sousední kontakt musí
po značce přijmout a změnit slova dříve, než se vrátí B. Lze navrhnout
sousední zbytek modulo 2 shodný s výsledkem B a odlišný od původního
slova; odlišná hodnota stejné parity umožní po značce pohyb. To je
konstrukční podmínka. Tento dokument netvrdí, že ji zabudoval do
původního zdroje, ani že sestavil úplný autonomní detektor.

## 4. Čistý záznam vyžaduje rozlišené stráže nebo další neizometrický mechanismus

Následující věta je o pevných slovech relativních kontaktů C, nikoli o
obecné rezonantní dynamice B.

**Věta.** Uvažujme dva různé vstupy, stejnou pomocnou zásobu a stejný
počáteční archiv. Nechť se při pevném konečném slově C pro oba vstupy
shodují všechny výsledky stráží (přijato/odmítnuto). Jestliže se zdroj
i všechny ostatní pomocné souřadnice přesně vrátí, nesmí archiv
obsahovat rozdílné záznamy.

**Důkaz.** Pro shodnou větev každého kroku působí na oba celé stavy
tatáž lineární mapa nad K. Přijaté C je jednotkové vzhledem k součtu
h: v souřadnicích střed/mezera ponechá střed a násobí mezeru rho,
kde `h(rho)=1`. Odmítnutí je identita. Součin tedy zachovává také
kladnou kvadratickou vzdálenost `sum q(x_i-y_i)` mezi oběma celými
stavy. Původně se oba stavy liší pouze ve zdroji. Pokud se zdroj vrátí
a vzniknou navíc dva různé záznamy, výsledná vzdálenost je původní
vzdálenost plus kladná vzdálenost mezi archivy, spor. □

Konstrukce s různými strážemi tuto větu obchází. Nejde o zákaz
vratného konečného klasifikátoru; jde o nutný požadavek na jeho
mechanismus. Pouhý lineární převod harmonického odečtu nemůže zároveň
zdroj bez změny vrátit a nechat nový rozlišující záznam.

## 5. Co bylo skutečně ověřeno

**Přečteno:** uvedené zdrojové soubory na přesné revizi a relevantní
kontaktní pravidla aktuálního Kánonu. Kánon ověřil koordinátor oproti
živému main `aec3b579fe6ec3c77d44a555bc2f773017ded43f`, obsahový
otisk `3e88ebe52bafbcb521285dbe8ce907ee3324975c1563791575d7aa5d89b77b3d`.

**Přepočteno vlastní implementací:** `check_obstruction.py` nepřebírá
žádný zdrojový modul. Používá celočíselnou bázi
`(1,rho,rho^2,rho^3)` a cyklický součin před normalizací.
Kontroluje všech 15 párů trajektorií, jejich úplné návraty, inverze,
účty, normové dějiny, vrcholové dějiny a opačné proudy. Dalších
128 konečných případů kontroluje reflexní kovarianci obecných polí.
Rozšíření `4×4` a `4×6` zachovávají původní vstupní buňky a doplňují
další řady deterministicky různými referencemi; ověřují invariant
mezer i trvalé odmítání původních lichých B portů.

**Spuštěno:**

```bash
python3 check_obstruction.py > result.json
```

Výsledky jsou v `result.json`. Konečné kontroly jsou auditem výše
uvedených důkazů; nejsou náhradou univerzálních indukcí.

**Neověřeno/nepostaveno:** úplná autonomní čtečka RF-READ-L1,
rozhraní jinými porty, nejmenší aparát, obecný zákaz všech nativních
detektorů, trvalá paměť bez časového okna nebo fyzikální výklad proudu.
Tato kontrola vznikla ve stejné relaci jako hlavní práce, není vnější
nezávislou oponenturou ani veřejnou dvouarchitekturní bránou.
