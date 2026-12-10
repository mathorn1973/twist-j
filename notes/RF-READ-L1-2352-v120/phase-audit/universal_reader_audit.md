# Oponentura společného kontaktního detektoru proudu

**NON-CANONICAL · podklad pro v120 · candidate-T / candidate-C.**

## Verdikt

Předložený pevný program kontaktů skutečně zapisuje znaménko proudu do
připravené cyklické paměti. Tentýž seznam **168 kroků F a 16 850 pokusů C**
funguje pro všech 30 zdrojů z PR #2352 a všech pět počátečních obsazení
výstupní paměti. Po skončení je celý původní zdroj včetně bitu obnoven,
pracovní paměti jsou vyčištěny vratným odvoláním výpočtu a výstupní fáze
je \(m+1\) právě pro záporný proud; jinak je \(m\).

Jde o skutečnou permutaci slov vykonanou přijatými kontakty, se započtenými
čtecími a paměťovými slovy. **Není to ještě autonomní přístroj H3.** Program
mezi kroky F vkládá 100 vybraných kontaktů, na konci přepne znaménko zápisu
a po 84 krocích vloží dva další čtecí bloky. Nosič rozvrhu, jeho místní
spouštění, čítač a geometrické vložení těchto kontaktů nejsou součástí 39
slov. Jejich cena zůstává otevřená; RF-READ-L1 se tímto výsledkem neuzavírá.

## 1. Rozsah nezávislé kontroly

Pomocník nejprve algebraicky posoudil předaný popis konstrukce a napsal
vlastní program `universal_reader_verify.py`, aniž četl primární detektorový
kód. Použil svůj předchozí pěti-souřadnicový celočíselný engine
`verify_phase.py`. Před prvním dokončeným během obdržel zprávu o úspěchu
primárního programu a jeho mezi zpětného působení 5. Tato kontrola proto
není označena za slepou. Jde o odděleně napsanou implementaci v téže relaci,
nikoli o vnější nezávislou oponenturu.

Výsledky:

- 500 případů obecné fázové brány K: všech pět vybraných fází, všech pět
  vstupních fází, všech pět obsazení cíle a všechny čtyři nenulové přírůstky.
- 150 celých detektorů: \(3\times5\times2\times5\) kombinací materiálu,
  fáze, počátečního bitu a obsazení výstupu.
- U každého celého detektoru také skutečná opačná kompozice všech
  zaznamenaných příkazů. Vrátila všech 39 slov a bit.
- Po každém 100kontaktním čtení přesná obnova všech 32 zdrojových slov
  a bitu. Ze sedmi přidaných slov se smí v této fázi změnit pouze pár A.
- Zachování obou lineárních součtů, Hermitovského účtu a skalárního účtu.

Všechny kontroly prošly. Program využil 76 různých úplných zdrojových stavů
a 290 různých dvojic vstupů do přímého či zpětného kontaktu. Opakované
výskyty stejných stavů používají uchované výsledky týchž přesných funkcí;
žádný jednotlivý kontakt z programu se nevynechává.

## 2. Kontaktní základ a brána H

Na sudé mezeře C zachovává střed a násobí poloviční mezeru \(\rho\).
Na liché mezeře je totožností. Podmínka sudosti zůstává na připuštěné
větvi zachována, takže na celém nosiči platí \(C^5=I\) a \(C^{-1}=C^4\).
Každý C zachovává součet obou slov i součet jejich Hermitovských norem.

Pár D má tvar \((2j^a,-2j^a)\), kde \(j=\rho^3\). Nechť P je buď nula,
nebo liché slovo. Položme \(T=C(P,D_+)\), \(B=C(D_+,D_-)\) a
\(r=2\delta\bmod5\). Slovo vykonávané zleva doprava je

\[
H_\delta=T\,B^r\,T^4\,B^{5-r}.
\]

Je-li P nula, první T vytvoří liché D+, takže B^r odmítne. T^4 vrátí
P a D+; poslední B změní exponent j o \(-2r=\delta\bmod5\).
Je-li P liché, obě části T odmítnou a obě části B se zruší. Proto

\[
(P,a)\longmapsto(P,a+\delta[P=0]).
\]

Celé slovo má 10 pokusů C. Test nuly není samostatnou vloženou bránou:
rozlišení plyne z přesné parity v přijatém kontaktu. Omezení „nula nebo
liché“ je součástí dokázané vstupní smlouvy. Pro libovolné nenulové sudé
slovo by tento závěr nebyl oprávněný.

## 3. Fázová brána K

Použije se skutečné půjčené slovo \(R=2\) a přidané
\(P=j-j^4\). Předsunuté \(C(D_+,D_-)^s\), kde
\(s=3(1-b)\bmod5\), převede vybranou fázi b na fázi 1.

Pro tuto fázi mají po \(C(R,D_+)^2\) slova R a D+ hodnoty

\[
R=j+j^4,\qquad D_+=2+j-j^4.
\]

Další \(C(R,P)\) dává R=2j a P=0. Pro každou jinou fázi je rozdíl R−P
lichý: modulo 2 je roven \(1+j+(1+j^4)j^a\), což mizí právě pro a=1,
protože \(1+j=j(1+j^4)\) a \(1+j^4\) je nenulové v tělese
\(\mathcal O/2\mathcal O\).

Následující H tedy posune cílový pár M právě pro fázi b. Inverzní W a
inverzní předsunuté otočení vrátí celý zdrojový pár, R i P:

\[
K_{b,\delta}:(a,m)\longmapsto(a,m+\delta[a=b]).
\]

Pro b=0,2,3,4 použitá v detektoru má K přesně 25 pokusů C. Vlastní
ověřovač ponechává pět identických otočení navíc i pro b=1, které detektor
nepoužívá. To nemění jeho funkci; tuto volbu je nutné zohlednit při porovnání
obecné brány s úspornější implementací b=1.

## 4. Rozpoznání jednotlivého proudového bloku

Bezprostředně po F se vezmou skutečná slova
\(X=\mathrm{CORR}(0,0)\) a \(Y=\mathrm{CORR}(1,0)\).
Připravený pár S začíná ve fázi 0, tedy jeho dvě slova jsou 2 a −2.

První H připíše \(z_0=[Y=0]\). Po C(X,Y) druhý H připíše
\(2z_1=2[Y=0]\) a C^4(X,Y) obnoví zdroj. Tím vznikne
\(S=z_0+2z_1\). Všechny potřebné kontroly Y jsou skutečně nula nebo
liché slovo.

| Zdrojový řez | \(z_0\) | \(z_1\) | Fáze S | Přírůstek A |
|---|---:|---:|---:|---:|
| Smíšený řádek, blok začal bitem 0 | 0 | 0 | 0 | 1 |
| Smíšený řádek, blok začal bitem 1 | 0 | 1 | 2 | −1 |
| Připravený řádek bez aktivního B | 1 | 0 | 1 | 0 |
| Řádek změněný aktivním B | 1 | 1 | 3 | 0 |

Zápis do A provedou \(K_{0,1}\) a \(K_{2,-1}\). Obrácené H v opačném
pořadí vymažou S vratně a obnoví přesný původní zdroj. Cena je
\(25+25+25+25=100\) pokusů C. Žádné rozhodnutí programu se neřídí hodnotou
matematické stopy ani čtením znaménka na hostitelském počítači.

## 5. Proč právě 84 kroků

Každý původní proudový blok dává jediný smíšený řez a přenos
\(5(−1)^p\). Za celou periodu se do A přičte \(W_Q/5\).
Číslo 84 je společným násobkem obou period 14 a 12. Po 84 krocích se
zdroj vrátí a obsah A je

\[
A_{84}=\frac{84}{T}\frac{W_Q}{5}\pmod5.
\]

| Materiál | Kladný proud | Záporný proud |
|---|---:|---:|
| \(1\) | 1 | 4 |
| \(J^2\) | 2 | 3 |
| \(J^{-2}\) | 1 | 4 |

Brány \(K_{3,1}(A,Z)\) a \(K_{4,1}(A,Z)\) tedy zapíší do libovolně
obsazeného výstupu Z právě jeden krok pro záporný proud. Druhých 84 kroků
opakuje tutéž zdrojovou dráhu a používá opačné přírůstky A; A se vrátí
do fáze nula. Výsledná přijatá operace je

\[
(d,k,p;S=0,A=0,Z=m)
\longmapsto(d,k,p;S=0,A=0,Z=m+[W_Q<0]).
\]

Součet pokusů C je \(168\cdot100+2\cdot25=16850\), vedle 168 kroků F.
Celkem jde o 17 018 příkazů před rozložením F. Pokud se započítá také
16 párových C uvnitř každého F, je celkový počet pokusů C 19 538;
navíc proběhne 1 344 lokálních B a 168 změn globálního bitu.

## 6. Účty a zpětné působení

Původní zdroj má 32 slov. Přidává se sedm zářivých slov: P a tři
protilehlé páry S, A, Z. Slovo R je půjčeno ze zdroje, není novou
nezapočtenou referencí. Každý pár má účet 16; \(q(P)=5\). Přidaný účet
je tedy přesně 53 a celkové účty jsou 133, 213, 213.

Úplný přidaný Hermitovský účet je \(26+\varphi\), přidaný lineární
zářivý součet je \(P\). Celé účty jsou

| Materiál | \(L_m\) | \(L_r\) | \(H\) | \(Q\) |
|---|---|---|---|---:|
| \(1\) | 0 | \(j-j^4\) | \(66+\varphi\) | 133 |
| \(J^2\) | 0 | \(j-j^4\) | \(130-47\varphi\) | 213 |
| \(J^{-2}\) | 0 | \(j-j^4\) | \(82+49\varphi\) | 213 |

Čtení na zdroj skutečně působí. Uvnitř kontaktních slov se jeho vlastní
skalární účet mění v rozmezí 75 až 85 pro první materiál a 155 až 165
pro zbývající dva. Celý účet zdroje s aparátem zůstává přesně zachován.
Po každých 100 kontaktech se všechna zdrojová slova vrátí doslova,
nikoli pouze ve svém účtu. Hodnota 5 je zde ověřená mez tohoto konkrétního
programu a konečné rodiny, nikoli obecný zákon minimálního zpětného působení.

## 7. Vratnost a přesná otevřená mez

Každý příkaz programu je globálně vratný: F má přijatou inverzi H3
na původních 32 slovech a C má inverzi C^4. Proto je i pevný program
globálně bijektivní. Čisticí druhá polovina není ztrátový reset. Samostatná
inverzní kontrola obrací doslovný seznam příkazů a používá přímý vzorec
C^{-1}; nerozepisuje každý zpětný kontakt na čtyři přímé pokusy.

Chybějící autonomní řadič není pouze drobná technická podrobnost. F se
provádí na původním toru, zatímco sedm pomocných slov během něj stojí.
Mezi F se vybírají konkrétní dvojice, včetně spojení půjčené reference se
vzdálenými pracovními páry. Pro nativní H3 by bylo potřeba ukázat jeden
pevný nosič, lokální rozmístění všech slov, započtenou časovací přípravu
a jediný zákon F na tomto rozšířeném nosiči, který celý sled sám vykoná.
Tyto údaje zde nejsou.

Proto tento výsledek odstraňuje překážku „harmonické rozlišení nemá
žádný vratný kontaktní zápis do paměti“. Neodstraňuje chybějící autonomní
provedení. Z této absence také neplyne obecný důkaz, že autonomní H3
detektor nemůže existovat.
