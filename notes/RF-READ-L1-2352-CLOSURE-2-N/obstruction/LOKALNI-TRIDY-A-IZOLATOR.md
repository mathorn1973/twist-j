# Místní zbytkové třídy H3, dva přípustné zdrojové porty a nejlevnější izolátor

**NON-CANONICAL · podklad pro v120 · candidate-T / candidate-C.**

Základ je přesný H3 zákon a třicet původních příprav z
[PR #2352](https://github.com/mathorn1973/twist-j/pull/2352), revize
`1317209e2fa3a8165513d9910f866e9348dc09e6`.
Tento díl rozšiřuje předchozí zákaz lichých B portů. Nedokazuje obecnou
neexistenci čtečky RF-READ-L1.

## 1. Výsledky

1. Z 625 místních čtveřic zbytků modulo `lambda=1-j` leží **400 mimo
   resonanční kužel**. Na takovém místě B nemůže nikdy přijmout, nezávisle
   na vyšších koeficientech a libovolné další zásobě.
2. Nejjemnější invariantní rozklad, který závisí pouze na zbytcích jedné
   buňky, má **425 jednoprvkových a 50 čtyřprvkových tříd**, tedy 475 tříd.
   Každá elementární povolená zbytková šipka má přesný celočíselný příklad.
   Není tím tvrzena globální dosažitelnost všech členů třídy v jediném
   uzavřeném H3 ději.
3. V původním zdroji #2352 může B působit pouze na **dvou** buňkách
   `(x,y)=(0,0),(2,0)`. Všech ostatních šest původních buněk má B
   zakázané navždy. Výsledek drží i po rozšíření soustavy, pokud se
   zachovají původní počáteční sloty a jejich role.
4. Všech třicet zdrojů lze přesně vložit do `4×ny`, pro **každé sudé
   ny>=4**, s jedinou společnou statickou zásobou o **Q=8**. Celý zdroj
   sleduje původní C i B řezy; zásoba se nikdy nezmění. Q=8 je ostré
   minimum pro řádková rozšíření, která zachovají i první původní C řez
   při počátečním bitu p=1. Je to izolátor, nikoli detektor.
5. Řádkový nástavec, který zdroj zachová na každém původním C/B řezu,
   nemůže získat fázi k. Směr proudu proto v této třídě nezměří. Každý
   úspěšný nástavec musí zdroj alespoň dočasně ovlivnit.
6. V libovolném řádkovém nástavci s jedním společným počátečním stavem
   ještě po prvním tiku žádná přidaná buňka nezná k. Čtecí okno pro všech
   třicet směrů tedy v této geometrii nemůže být jediný tik.

## 2. Přesné místní invarianty

Pracujeme v `O=Z[j]`, `Phi_5(j)=0`, `rho=j^2`, `J=1+rho`,
`I=J^-1`. Zbytek modulo lambda označme res. Platí

```text
O/(lambda) = F5,
res(rho)=1, res(J)=2, res(I)=3, res(h(J))=4,
res(conjugate(z))=res(z).
```

V místní čtveřici `(a,b,c,e)=(MAT0,MAT2,CLK,CORR)` použijeme nepůlené
mezery `D=a-b`, `F=c-e`. Pro popis třídy stačí šest zbytkových údajů

```text
m = 3 res(a+b),  n = 3 res(c+e),
u = res(D),      v = res(F),
S = u^2+v^2,     P = uv,
```

vše v F5. Číslo 3 je inverze 2. Nepůlené mezery dovolují výrok použít
i v okamžiku, kdy parita nepovolí dělení dvěma uvnitř O.

### Věta A: nutná podmínka B a její trvalost

**B může přijmout pouze při S=0. Pokud S!=0 na začátku, B na tomto
místě nikdy nepřijme.**

Přijatý C mění každý adresovaný slot o
`+(rho-1)(a-b)/2` nebo opačnou hodnotu. Půlená mezera je integrální
a `rho-1` je násobek lambda. C tedy zachovává všechny jednotlivé
slotové zbytky. Odmítnutý C je identita.

Na paritně přípustném řezu má B půlené mezery `d=D/2`, `f=F/2`.
Jeho první norma vyžaduje `res(f)^2=4 res(d)^2`; druhá
`res(d)^2=4 res(f)^2`. Protože `4=-1` v F5, obě vyžadují S=0.
Mimo kužel B odmítá, takže nemůže zbytky změnit a kužel později
zpřístupnit. C je také nemění. To je úplná indukce. □

Je-li B přijat, působí na nepůlené mezery jedním z předpisů

```text
(u,v) -> (2u,3v),    (u,v) -> (3u,2v).
```

Přitom `m,n` zůstávají stejné, stejně jako `P=uv`, protože `2*3=1`.
Součet S se násobí čtyřmi, ale při aktivním B je již nulový.
**m, n, S a P jsou tedy místní invarianty celého H3.**

### Věta B: úplný rozklad zbytkových tříd

Na F5^2 má rovnice `u^2+v^2=0` devět řešení: `(0,0)` a osm
nenulových bodů `v=+2u` nebo `v=-2u`. Mimo těchto devět bodů je
šestnáct dvojic, na kterých je B trvale zakázáno. Jejich u,v zůstávají
jednotlivě stejné. Také `(0,0)` zůstává stejné na úrovni zbytků,
přestože odpovídající vyšší koeficienty mohou dovolovat skutečný B.

Osm nenulových bodů se dělí podle invariantního P do dvou tříd:

| P | Dvojice (u,v) |
|---:|---|
| 2 | `(1,2), (2,1), (4,3), (3,4)` |
| 3 | `(1,3), (2,4), (4,2), (3,1)` |

V každé třídě `diag(2,3)` cyklicky posouvá čtyři body a
`diag(3,2)` jde opačně. Pro každou z 25 dvojic středů m,n proto
vzniká 17 jednoprvkových tříd a dvě čtyřprvkové:

```text
25*17 = 425 singletonů,
25*2  = 50 čtyřprvkových tříd,
425 + 50*4 = 625 úplných místních zbytkových stavů.
```

Pro úplnost zbytkového přechodového vztahu jsou nutné skutečné
celočíselné příklady každé jeho hrany. Pro první směr zvolme libovolné
nenulové integrální d s potřebným zbytkem a položme `f=+Jd` nebo
`f=-Jd` tak, aby seděl zbytek v. Potom přesně
`h(f)=h(J)h(d)` a B1 přijme. Pro opačný směr zvolme f a
`d=+Jf` nebo `d=-Jf`; přijme B2. Libovolné požadované středy lze
přičíst k oběma členům příslušného páru. Pro `(u,v)=(0,0)` ukazuje
`d=lambda`, `f=J lambda`, že B může pracovat i v jednoprvkové zbytkové
třídě.

Tyto příklady lze vložit do celého pole s konstantními drahami tak,
aby C před místním B nic nezměnilo. Žádné jemnější rozdělení pouze
těchto místních zbytků proto není invariantem všech přípustných H3
vstupů. To není tvrzení, že se libovolný konkrétní úplný vstup dostane
do všech čtyř členů své zbytkové třídy. □

## 3. Jediné dvě možné B přípojky původního zdroje

Ve všech pěti fázích platí `res(rho^k)=1`. Položme `r=res(d)`, tedy
r=1 pro d=1 a r=4 pro obě rodiny d=J^2,J^-2. V každé původní buňce
je `u=res(D)=2r`, a proto u^2=4. Radiační mezery dávají:

| Původní místo | v=res(F) | S=u²+v² | B |
|---|---:|---:|---|
| `(0,0)` | 1 | 0 | Možné |
| `(2,0)` | 4 | 0 | Možné |
| `(0,1)` | 3 | 3 | Trvale zakázané |
| `(2,1)` | 2 | 3 | Trvale zakázané |
| Lichá x, oba řádky | 0 | 4 | Trvale zakázané |

Každý připojený děj proto musí respektovat, že původní CORR může
místním B ovlivnit vertikální MAT/CLK pouze v těchto dvou vrcholech.
Změna počtu řádků, délky běhu nebo velikosti zásoby šest zavřených
přípojek neotevře. Nové buňky mohou mít jiný počáteční zbytkový typ;
tyto přijímače nejsou zákazem vyloučeny.

### Přesný zákaz jednoho navrženého přepisu přípravy

Původní liché CLK mají zbytek nula. Protože na těchto místech B nikdy
nepřijme a C drží zbytek každého slotu, jejich zbytek zůstane nula
navždy. Například nahrazení lichých CLK hodnotami `+c,-c`, kde
`c=(1,0,2,1)` v bázi `(1,j,j^2,j^3)`, vyžaduje zbytky 4 a 1.
**Takovou přípravu na stejných původních adresách nelze nativně
vyrobit z žádného z třiceti původních zdrojů, ani s libovolnou další
zásobou.** Nová přímo dodaná příprava může mít vlastní správný nativní
děj. Není však dosaženou přípravou původního zdroje. Přesun informace
do nových přijímačů je jiná, samostatně dokazovaná smlouva.

## 4. Společný statický izolátor s ostrou cenou Q=8

Rozšiřme původní `4×2` na `4×ny`, kde ny je sudé a ny>=4. Původní
buňky zůstanou v řádcích y=0,1 beze změny. Všechny přidané sloty jsou
nula kromě čtyř CLK:

```text
CLK(0,2) = CLK(0,ny-1) = +j,
CLK(2,2) = CLK(2,ny-1) = -j.
```

Tato zásoba je stejná pro všechny tři materiály, pět fází a oba bity.
Její úplné účty jsou

```text
M_aux = 0, R_aux = 0, H_aux = 4, Q_aux = 8.
```

### Proč všechny kontakty fungují přesně

Materiálová slova původního zdroje jsou vždy jednotky: jejich možné
faktory jsou `1,J,I,J²,I²` a znaménka. Mají nenulovou paritu v F16,
takže kontakt s přidanou nulou odmítne.

Původní CLK na lichých sloupcích zůstává nula. S přidanou nulou se
tedy nic nemění. Na sudých sloupcích má původní CLK v normálních
řezech hodnotu ±2. Po aktivním B jsou jeho možné parity v bázi
`(1,rho,rho²,rho³)` přesně v následující množině:

```text
0000, 0100, 0101, 0110, 0111, 1000, 1011, 1100.
```

Parita `j=rho³`, tedy `0001`, mezi nimi není. Uvedený seznam lze
odvodit přímo: pro r=rho^e, e=1,2,3,4 má vrchol po B CLK
`r-1-s(1+r)`, kde s je J nebo I; opačný vrchol má opačné znaménko.
Redukce těchto osmi integrálních výrazů modulo 2 a přidání parity
±2 dává uvedenou množinu. Všechny hraniční CLK kontakty proto odmítají.

Přidané nenulové CLK se při ny=4 potkají se stejnou hodnotou a nic
nezmění. Při ny>=6 se mohou potkat jen s nulou; kontakt odmítne na
paritě. Ostatní nové páry jsou nulové. B v přidaných buňkách odmítá
nebo fixuje nuly, neboť materiálová mezera je nula a nenulový CLK je
lichý. Přidaná CORR jsou nulová na celých řádcích.

Původní vertikální C ve všech původních trajektoriích slova buď
fixovala, nebo odmítala. Nahrazení staré švové dvojice dvěma odmítajícími
hraničními kontakty tedy zachová přesně celý původní C řez. Odtud
místní B zachová přesně původní další řez. Indukce platí pro celou
trajektorii a všechny její návraty. Přidaná pole jsou doslova statická.

Zdroj tak má v rozšíření stejné nejmenší periody 14,12,12, stejný
proud a bit. Celkové Q rozšířených rodin je 88,168,168. Počet všech
slov ovšem vzroste na `16*ny`; nulové sloty z úplného stavu nezmizí.

### Důkaz ostrého minima v této třídě

Uvažujme libovolné řádkové rozšíření, které zachová první původní C řez
i pro počáteční p=1. Čtyři původní sudé CLK hodnoty ±2 se v tomto
řezu dotknou čtyř různých nových hraničních CLK. Partner s hodnotou
nula by byl přijat a změnil by původní ±2, protože
`C(2,0)=(J,1-rho)`. Každý z těchto čtyř partnerů tedy musí být nenulový.

Každé nenulové z v O má q(z)>=2. Pro důkaz napišme jeho čtyři
celočíselné koeficienty jako `a0,...,a3` a doplňme a4=0. Pak

```text
2q(z) = sum_(0<=i<j<=4) (ai-aj)^2.
```

Pět koeficientů není konstantních. Rozdělení podle jednoho prahu mezi
nejmenší a největší hodnotou dává r a 5-r členů, kde 1<=r<=4. Alespoň
r(5-r)>=4 dvojic má rozdíl absolutní hodnoty nejméně jedna. Tedy
2q(z)>=4. Čtyři nenulové hraniční CLK vyžadují Q_aux>=8. Uvedený
izolátor této meze dosahuje. □

Minimum není minimem detektoru ani libovolného geometrického vložení.
Je přesně minimem dodané zásoby při uvedeném zachování řádků a C řezu.

## 5. Dokonalé zachování staré trajektorie nic nevyčte

**Věta C.** Přidejme pouze celé řádky, zachovejme původní buňky a
zvolme jeden společný pomocný stav. Předpokládejme, že pro všech
třicet vstupů zůstane celý původní zdroj na každém C i B řezu přesně
stejný jako v izolované trajektorii. Potom přidaný přístroj nemůže
zaznamenat směr proudu pro všech třicet vstupů.

Původní vertikální C nikde nemění slovo. Každý C mezi zdrojem a
nástavcem proto musí původní slovo také ponechat stejné. Přijatý C
zachovává součet dvojice, takže musí ponechat stejného i pomocného
partnera. Odmítnutý C je identita. Žádný kontakt přes řez tudíž nic
nepředává. B je uvnitř celé buňky a nepřekračuje řez.

Pomocný stav se proto vyvíjí nezávisle na k; může záviset na globálním
p, které řídí také jeho párování, ale pro pevné d,p jsou jeho trajektorie
stejné ve všech pěti fázích k. Směr původního proudu při pevných d,p
se s k mění v každé ze tří materiálových rodin. Žádný odečet pomocné
paměti tyto rozdílné požadované odpovědi nerozliší. □

Tato věta nezakazuje vrátit zdroj až na konci měření. Dočasné zpětné
působení přes dva otevřené vrcholy je právě cestou, kterou věta nechává
volnou. Samotné zachování účtů se nezaměňuje s nezměněností zdroje.

## 6. První tik řádkového nástavce je k-slepý

**Věta D.** Při stejných d,p a společném pomocném stavu jsou po prvním
tiku všechna přidaná slova stejná pro všech pět k, ať jsou zvoleny
jakkoli další celočíselné reference.

Na počátku je jediná závislost na k ve dvou CORR slovech původního
řádku y=0. CORR kontakty jsou vodorovné a do přidaných řádků nejdou.
Všechny MAT/CLK vstupy prvního vertikálního C jsou na k nezávislé.
Proto je celý přidaný C řez k-slepý. Následující B je místní, takže
tuto slepotu v přidaných buňkách nezmění. K může ovlivnit původní
vrcholový B a jeho výstup se do nástavce dostane vertikálním C
nejdříve ve druhém tiku. □

To platí pro pevnou šířku nx=4 a doplňování řádků. Rozšíření šířky
může přidat přímý vodorovný kontakt k původnímu CORR a je jinou třídou.

## 7. Ověření a omezení

Program `verify_obstruction2.py` má vlastní aritmetiku v bázi
`(1,rho,rho²,rho³)` a nepřebírá žádný zdrojový modul. Používá pouze
celá čísla a standardní knihovnu. Příkaz:

```bash
python3 verify_obstruction2.py > RESULTS-new.json
```

Uložený výstup `RESULTS.json` zaznamenává:

- úplný rozklad 625 místních zbytkových stavů;
- 2 500 konkrétních integrálních vstupů a 425 přesných resonantních
  příkladů obou orientací zbytkových hran;
- všech 30 původních vstupů s jednou společnou další zásobou na
  `4×4` a `4×6`: 60 běhů, 1 920 tiků, 11 520 kontrol šesti
  zakázaných původních B portů, účty a doslovné inverze;
- 12 skupin prvních tiků, ve kterých přidaný úplný stav nezávisí na k;
- izolátor Q=8 na `4×4`, `4×6`, `4×8`, `4×10`: 120 celých původních
  period, 1 520 tiků, shoda úplných zdrojových C/B řezů a statická
  doslovná pomocná pole.

Všeobecné závěry stojí na důkazech, nikoli na délce konečných běhů.
Nejde o cizí nezávislou oponenturu ani dvouarchitekturní veřejnou bránu.

**Přečteno:** přesný zdroj H3 a současné kontextové konstrukce #2364 a
#2366. **Spuštěno a přepočteno zde:** výše uvedený vlastní ověřovač.
**Nedodáno:** autonomní měřicí rozhraní s dočasným zpětným působením,
úplná čtečka původních třiceti směrů, její minimum nebo obecný důkaz
její neexistence. Účet Q=8 patří izolátoru, nikoli dosud nesestrojenému
detektoru.
