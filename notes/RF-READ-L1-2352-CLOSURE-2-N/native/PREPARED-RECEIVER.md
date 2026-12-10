# Připravený autonomní zapisovač směru proudu na osmi buňkách H3

**NON-CANONICAL · L1 · podklad pro v120.** Matematický důkaz a konečný
celočíselný audit nové připravené rodiny. Nejde o nativní přípravu tohoto
přístroje z původního zdroje PR2352 ani o bezpodmínečné uzavření RF-READ-L1.

## Výsledek

Na úplném toru `4×2`, se všemi 32 slovy a původním bitem párování, funguje
**jediné nezměněné pravidlo H3**. Mezi jeho tiky se nevkládá žádný kontakt,
přepínač ani zásah. Po přesně 312 ticích jsou všechna radiační slova,
materiál v sudých sloupcích a původní bit vrácené. Dvě materiálové paměti
v lichých sloupcích mají zapsaný posun, který rozlišuje znaménko skutečného
skalárního proudu celého připojeného přístroje. Toto znaménko souhlasí také
se znaménkem odpovídajícího původního zdroje #2352.

Zápis funguje pro všech 30 voleb `d,k,p` a všech **25 nezávislých počátečních
obsazení obou pamětí**. Celkem bylo doslovně přepočteno 750 úplných vstupů.
Účet celého přístroje je 112 pro `d=1` a 202 pro obě další rodiny.

Vstupní příprava je však nová. Do původně prázdných CLK portů v lichých
sloupcích vkládá pevné reference a mění dva materiálové partnery. Má jiný
lokální zbytek modulo `1-j`. **Na stejných pojmenovaných portech ji nelze
nativně připravit z původního zdroje #2352, ani připojením libovolné zásoby
k původní kontaktní gramatice.** Tento konkrétní zákaz se vysvětluje níže;
není vydáván za obecný zákaz všech dalších H3 čteček.

## 1. Připnuté zdroje a význam přípravy

Původní proudový zdroj:

- [PR2352](https://github.com/mathorn1973/twist-j/pull/2352),
  `1317209e2fa3a8165513d9910f866e9348dc09e6`.

Přečtené nové vzory skutečného místního řízení:

- [PR2364](https://github.com/mathorn1973/twist-j/pull/2364),
  `f0c81632bda48a40c921c9702d57bca8fb51dbb7`.
- [PR2366](https://github.com/mathorn1973/twist-j/pull/2366),
  `39cad26fa56e1064387db56b2d17652b55c851df`.

Jejich potvrzené výsledky nejsou vydávány za náš přepočet. Zde se používá
vlastní implementace H3 a zvlášť odvozená nová příprava. Stejně jako u
uvedených zdrojů jsou torus, jeho orientované hrany a připravená slova
předpokladem. Nevytváří se nová prostorová geometrie ani fyzikální jednotka.

Píšeme `rho=j²`, `J=1+rho`, `I=J^-1`, `Delta=1-rho`,
`phi=-j²-j³` a `Theta=h(J)=2-phi`. Materiál je
`d∈{1,J²,I²}`. Všechna slova leží v `O=Z[j]`.

Zvolme pevnou referenci

```text
c = 2J + Delta rho^4 = 1 + 2j² + j³,
h(c) = 4-phi,  q(c)=7.
```

Má tedy čtyřkoeficientový zápis `(1,0,2,1)`. Neobsahuje neznámou vstupní
fázi, bit ani znaménko proudu.

## 2. Celý počáteční stav

Označme obsazení pamětí `m,n∈Z/5`. Na `y=0` jsou materiálové dvojice

| x | MAT0 | MAT2 |
|---:|---|---|
| 0 | d | -d |
| 1 | rho^m d | -rho^m d |
| 2 | d | -d |
| 3 | rho^n d | -rho^n d |

Na `y=1`:

| x | MAT0 | MAT2 |
|---:|---|---|
| 0 | d | -d |
| 1 | -J rho^m d | +J rho^m d |
| 2 | d | -d |
| 3 | -I rho^n d | +I rho^n d |

Na **obou řádcích** je CLK `(-2,c,2,-c)`. CORR je na řádku `y=0`
`(2rho^k,0,-2rho^k,0)` a na řádku `y=1` zcela nulové. Počáteční bit je
libovolné `p∈{0,1}`. Tím je určeno všech 32 slov a celý bitový stav.

Paměť tvoří osm materiálových slov obou lichých sloupců, se dvěma
nezávislými fázemi. Nejde o další neúčtovaný registr. Příprava těchto
partnerů závisí na materiálu `d`, nikoli na `k,p,m,n` mimo výslovný kód
paměti. Společný aparát nezávislý i na neznámém materiálu zde tvrzen není.

## 3. Přijaté nativní zákony

H3 nejprve provede své původní párování C podle bitu. MAT0, MAT2 a CLK
se párují svisle, CORR vodorovně. Na páru `(u,v)` se při lichém rozdílu
kontakt odmítne. Jinak `a=(u+v)/2`, `b=(u-v)/2` a výstup je
`(a+rho b,a-rho b)`. Jde vždy o integrální dělení dvěma po ověření parity.

Následuje původní místní B. Pro materiálový a radiační půlrozdíl `d0,f0`
použije B1 při `h(f0)=Theta h(d0)`, B2 při opačné rezonanci; násobí
`(d0,f0)` faktory `(J,I)`, respektive `(I,J)`. Oba středy zachovává.
Potom se překlopí původní bit. V této práci se žádná část zákona nemění.

## 4. Přesná redukce proudové části

Na normálním řezu má CORR řádku nula tvar

```text
(u,v,-u,-v),
u = rho^a + rho^b,
v = rho^a - rho^b,
a,b∈Z/5.
```

CLK má znovu původní hodnoty. Sudý materiál je obnovený a lichý materiál
má uvedený paměťový tvar. Počáteční přípravy leží na diagonále `a=b=k`.

Přímé dosazení do C dává:

```text
p=0: (a,b) -> (a,b+1),
p=1: (a,b) -> (a+1,b).
```

V normálním řezu mají `u,v` stejnou paritu, takže všechna čtyři skutečná
vodorovná setkání přijmou. Označme posunuté fáze `a',b'`.

### Sudé vrcholy

B na sudých vrcholech přijme radiační paritu právě při `a'=b'=e`.
Tehdy je příslušný radiační půlrozdíl `±(1+rho^e)`. Původní přesná tabulka
z #2352 proto platí i zde:

| d | e=0 | e=1 | e=2 | e=3 | e=4 |
|---|---:|---:|---:|---:|---:|
| 1 | 0 | B1 | B2 | B2 | B1 |
| J² | 0 | B2 | 0 | 0 | B2 |
| I² | 0 | 0 | B1 | B1 | 0 |

### Liché snímací vrcholy

Modulo dva má pevné `c` zbytek `1+rho^4`. Paritní rovnost
`rho^a+rho^b=1+rho^4` má právě dvě uspořádaná řešení: `(4,0)` a `(0,4)`.
Rozdíl dvou různých neuspořádaných dvojic by jinak dával polynom stupně
nejvýše čtyři s nejvýše čtyřmi nenulovými koeficienty, dělitelný
ireducibilním `Phi5`, který má všech pět koeficientů nenulových. To není
možné. Diagonální dvojice dává nulu a také nevyhovuje.

V těchto dvou případech je radiační půlrozdíl na `x=1` přesně

```text
(a',b')=(4,0):  f=J,
(a',b')=(0,4):  f=rho+rho^4=-phi.
```

Jejich hermitovské hodnoty jsou `Theta` a `Theta^-1`. Dostáváme:

| Nové fáze | d=1 | d=J² | d=I² |
|---|---|---|---|
| (4,0) | B1 | B2 | odmítnutí |
| (0,4) | B2 | odmítnutí | B1 |

Stejná značka současně nastane na opačném lichém vrcholu `x=3`.
Na řádku jedna je B stále neaktivní: u lichých CLK slov nedělí dva
radiační rozdíl, zatímco sudé sloupce mají radiační normu 1, která není
rezonantní se žádnou z materiálových norem `1,Theta²,Theta^-2`.

## 5. Skutečné místní zapsání do paměti

V lichém sloupci 1 je materiálový partner `-Ja`. Když na horním místě
nastane B1, změní se jeho `a` na `Ja`. Následující skutečný svislý
kontakt potká antipodální dvojici `(Ja,-Ja)` a otočí obě hodnoty o `rho`.
Reciproční B2 pak vrátí horní materiál na `rho a`; dolní zůstane
`-rho Ja`. **Celá paměťová fáze m vzrostla o jednu.**

Při přímém B2 se horní materiál mění na `Ia`. Kontakt s `-Ja` odmítne
a paměť se nezmění. Důvodem odmítnutí je rozdílná nenulová třída modulo
dva; `J` neleží v pětičlenné podgrupě generované `rho` v `F16*` a ani
podíl `J/I=J²` v ní neleží.

Ve sloupci 3 s partnerem `-Ia` platí obrácený výběr: právě přímý B2
otočí paměť `n` o jednu. Tato změna vzniká z B, následujícího původního
C a recipročního B. Není zadaná jako další volená instrukce.

Při aktivním B změní příslušné dva protilehlé CORR vrcholy paritu. Všechny
následující vodorovné kontakty proto odmítnou. CLK příslušného místa také
změní paritu proti svému nezměněnému svislému partnerovi a odmítne.
Materiál se buď právě popsaným způsobem otočí, nebo odmítne. Reciprocita
B, která závisí jen na nezměněných normách, pak přesně obnoví všechna
radiační slova. Aktivní návrat tedy trvá dva tiky místo jednoho.

To dokazuje přesný normální návrat:

```text
(a,b,p,m,n) -> (a',b',p',m+dm,n+dn),
čas = 1+[přímé B je aktivní],
p' = p při aktivním B, jinak 1-p.
```

`dm=1` právě pro přímé liché B1 a `dn=1` právě pro přímé liché B2.
Při sudém B jsou oba nulové. Všechny souřadnice jsou modulo pět.

## 6. Úplná klasifikace dostupných cyklů

Výše odvozená mapa je konkrétní permutace 50 stavů `(a,b,p)` v každé
materiálové rodině. Z počátečních diagonál `(k,k,p)` se získají:

| Materiál a směr | Normálních kroků | Nativních tiků | Posun (m,n) | W_Q na každém řezu | W_H na každém řezu |
|---|---:|---:|---|---:|---|
| 1, kladný | 20 | 26 | (2,0) | +5 | `7-9phi` |
| 1, záporný | 20 | 26 | (0,2) | -5 | `-7+9phi` |
| J², kladný | 10 | 12 | (0,0) | +5 | `2+phi` |
| J², záporný | 20 | 24 | (0,2) | -5 | `3-11phi` |
| I², kladný | 10 | 12 | (0,0) | +15 | `6+3phi` |
| I², záporný | 20 | 24 | (2,0) | -15 | `-11+7phi` |

Úplný seznam stavů jednotlivých cyklů je v `reduced-results.json`; zde
není žádná volba cyklu podle žádoucího výsledku. Zbytek normálního nosiče
má desetitikové cykly, které neobsahují vstupní diagonály. Některé nesou
nenulový H tok s nulovou stopou. Nezahrnují se do tvrzené vstupní rodiny.

Pro skalární proud lze nezávisle použít jednoduché identity

```text
q(u)=3+5[a=b],
q(v)=5-5[a=b].
```

Při sudém párování je přenos změna `q(v)`; při lichém změna `q(u)`.
Reciproční čekání nic nepřenáší. Každý skutečný kontakt ověřovač počítá
také přímo z jeho slov. Svislé H i Q proudy a všechny CORR proudy druhého
řádku jsou vždy nulové. Úplný additivní slovní proud po celém cyklu je nula.

Po započtení 25 pamětí a skutečných čekacích stavů má nosič dosažitelný
ze 750 vstupů **3100 doslovných stavů**. Rozkládá se na deset 130cyklů,
deset 120cyklů a padesát 12cyklů. Periody 130 a 120 zahrnují pět otočení
neprázdného paměťového posunu; netvrdí se návrat celé paměti po 26 či 24
ticích. Nezapsané kladné rodiny J² a I² mají nejmenší úplnou periodu 12.

## 7. Společný odečet po 312 ticích

Číslo 312 je společný násobek 26, 24 a 12. Pro všechna obsazení pamětí
platí doslova

```text
F^312 E(d,k,p,m,n) = E(d,k,p,m+delta1,n+delta3).
```

| Materiál a směr | (delta1,delta3) | Skutečný W_Q za 312 tiků |
|---|---|---:|
| 1, kladný | (4,0) | +60 |
| 1, záporný | (0,4) | -60 |
| J², kladný | (0,0) | +130 |
| J², záporný | (0,1) | -65 |
| I², kladný | (0,0) | +390 |
| I², záporný | (1,0) | -195 |

V každém řádku mají všechny čtyři kladné vodorovné řezy stejný tok.
Podpisy kladného proudu `{(4,0),(0,0)}` jsou disjunktní s podpisy
záporného proudu `{(0,4),(0,1),(1,0)}`. Podpis nezávisí na konkrétním
`k`, jestliže znaménko zůstává stejné.

Pro původně nulové paměti dostává jednoduchý harmonický odečet nového
záznamu přesně dvě hodnoty:

```text
Tr[J rho^m] + Tr[rho^n] = 7  při kladném Q proudu,
                         2  při záporném Q proudu.
```

Tento poslední vzorec je **matematické čtení již skutečně zapsaných slov**.
Není další prováděnou instrukcí H3. Jeho nativní převedení do samostatného
radiačního nebo normového výstupu by vyžadovalo další referenci a rozhraní.

Při obsazené paměti se zaznamenává posun. K určení posledního znaménka
jen z konečného obsahu je nutné znát předchozí obsah, stejně jako u
vratného čítače. Předpis nic nepřepisuje a z jeho dokázaného tvaru plyne
`(F^312)^5=I` na celé slíbené rodině. Není tvrzena neomezená nezávislá
historie ani trvale zablokovaný výsledek po jednorázovém použití.

Čas 312 je pevná deklarovaná chvíle odečtu, nikoli nová operace nebo
fyzicky zkonstruované zastavení. Děj sám běží stále stejným F.

## 8. Úplné účty a skutečné zpětné působení

Všechna příprava má `M=R=0`. Materiál přispívá `18h(d)`, CLK a CORR
dohromady `40-4phi`. Obecně tedy `H=40-4phi+18h(d)` a
`Q=76+18q(d)`. Proto:

| Materiál | Úplná hodnota H | Úplný účet Q |
|---|---|---:|
| 1 | `58-4phi` | 112 |
| J² | `130-58phi` | 202 |
| I² | `76+50phi` | 202 |

Všech 32 slov se účtuje v každém kroku. Počáteční fáze `k,m,n` ani bit
žádný účet nemění. Rozdíl Q proti původní přípravě #2352 je 32 nebo 42;
to je rozdíl dvou příprav, nikoli zkonstruovaná cena jejich nativního
převodu. Materiálové partnery zde nelze považovat za bezplatné kopie `d`.

Čtení přidává skutečné liché B pulzy. V jedné 312tikové operaci nastanou
na lichých místech B změny po 48 tiků v rodině 1 a po 52 tiků v záporných
rodinách J² a I²; kladné J²/I² je nemají. Tyto pulzy mění skutečnou
radiační dráhu a prodlužují některé oběhy. Změny materiálu a radiace se
kompenzují přesně, v obou lineárních součtech, celém H i jeho půlstopě Q.

S přístrojem se **nemění znaménko Q proudu** pro žádný ze třiceti vstupů,
ale mění se jeho velikost za tik a jeho plná H hodnota. Nový H tok nemusí
mít stejné znaménko v obou reálných vnořeních. Zpráva proto tvrdí čtení
znaménka přesného skalárního proudu Q; neztotožňuje to s jediným směrem
fyzikální elektromagnetické energie.

## 9. Přesná překážka přípravy ze starých portů

V redukci modulo `lambda=1-j` je `rho=1`, `J=2`, `Theta=4` a těleso
zbytků je `F5`. Kontakt C zachovává zbytek každého pojmenovaného slotu.
Místní B může být aktivní jen tehdy, když materiálový a radiační
půlrozdíl splňují

```text
d0² + f0² = 0 modulo lambda.
```

Na původních lichých místech #2352 je radiační půlrozdíl nulový modulo
lambda a materiálový nenulový. Podmínka je tedy nenulová a B zde nemůže
začít. Dokud je B neaktivní, C zbytky zachovává, takže tento zákaz platí
indukcí pro libovolně dlouhý nativní děj, i když původní sloty kontaktují
další zásobu. Původní CLK zde má zbytek nula.

Nová reference `c` má zbytek `4`, její protějšek `-c` zbytek `1`. Tyto
hodnoty nelze na původní CLK porty vytvořit takovým dějem. Stejně tak
nová příprava úmyslně mění lokální podmínku na nulu a B povolí. Toto je
podstatná změna přípravy, nikoli pouhá zbývající programátorská práce.

Zákaz nevylučuje jiné nové porty, jinak umístěný přijímač nebo další
přesně popsané rozhraní. Neuzavírá obecnou existenční otázku připojené
čtečky původního zdroje. Také nedovoluje přidat bez účtu nový SWAP,
přeznačit porty nebo přepsat jejich zbytky.

## 10. Čitelnost materiálové paměti má další přesnou hranici

Násobení všech MAT slov v jednom sloupci stejnou pátou kořenovou fází
komutuje s H3 na této rodině a nemění žádné radiační slovo ani B
rozhodnutí. Zápis do společné sloupcové fáze tedy sám neposkytuje její
pozdější radiační čtení. Normy jednotlivých archivních slov se také
nemění. Relativní čtení vůči dalšímu skutečně přítomnému materiálovému
partnerovi by mohlo tuto hypotézu porušit, ale musí být sestrojeno na
společném nosiči a započteno. Samostatný porovnávač není automaticky
zapojením do právě dokázané 32slovové dráhy.

Tato práce tudíž dodává skutečný autonomní zápis korelovaný se směrem,
úplné účty, vratnost a jeho přesné dynamické působení. Nedodává nativní
převod staré přípravy ani celý další výstupní řetězec.

## 11. Skutečné ověření a zachovaný neúspěch

`native_h3_integer.py` je vlastní čtyřkoeficientový celočíselný stroj.
`verify_prepared_receiver.py` provedl všech 750 vstupů po 312 celých
ticích. Při každém tiku ověřil oba úplné řezy, všechny účty a doslovnou
inverzi. Pro třicet prázdných pamětí navíc obrátil celý 312tikový běh.
Každý skutečný kontaktní proud je počítán ze slov, nikoli jen z tabulky.

`verify_reduced_return.py` zvlášť provedl všech 3750 normálních stavů
`3×5×5×2×5×5` a ověřil celou odvozenou jednu- či dvoutikovou návratovou
mapu, včetně všech slov, značek, H/Q proudů a inverzí. Z její úplné
50stavové permutace v každé rodině vypočetl všechny cykly a odvodil
všech třicet výchozích klasifikací.

První 750audit selhal na pomocném počtu aktivních lichých B tiků:
v očekávání pro záporné J²/I² bylo omylem 26 místo 52. Původní kód,
otisk a skutečná chyba jsou zachovány v `first-audit/`. Oprava změnila
pouze tento pomocný počet, ne přípravu, dynamiku, paměť, čas, účty,
proud ani množinu vstupů. `CORRECTION.md` přesně popisuje rozdíl.
Opravený běh se neoznačuje za nový slepý pokus. Celá konstrukce byla
nalezena ve výsledkově otevřeném průzkumu; nejde o formální sondu.

Oba konečné audity: **PASS, exit 0, prázdný stderr**.

| Výstup | Bajtů | SHA-256 |
|---|---:|---|
| prepared-results.json | 1261114 | `8ae1b815dcc42c5b9ecf4cde367a5aff3f20f4fb23991da923943b342e32580a` |
| reduced-results.json | 23723 | `be90f89986caf74ef8fae8ad4c88c7e69db40a136b6c7a66653596222596014d` |

Reprodukce v témže adresáři, Pythonová standardní knihovna:

```bash
python3 verify_prepared_receiver.py > prepared-results.json
python3 verify_reduced_return.py > reduced-results.json
```

Jde o kontrolu v jedné relaci na jedné architektuře. Veřejná dvouarchitekturní
brána ani nezávislá vnější oponentura se tím neprohlašují za splněné.
