# Nejmenší proud v přesně vymezené nativní kruhové třídě

**NON-CANONICAL.** Následující výroky se týkají dodaného konečného H3 pole,
jeho původního pravidla a aritmetických účtů. Neztotožňují účet \(Q\)
s měřenou elektromagnetickou energií ani H3 s úplným autonomním stavem U.

Předchůdce je výslovný: [#2352, PROOF-REFERENCE,
1317209e2fa3a8165513d9910f866e9348dc09e6](https://github.com/mathorn1973/twist-j/blob/1317209e2fa3a8165513d9910f866e9348dc09e6/probes/P-H3-REFERENCE-CIRCULATION-2/PROOF-REFERENCE.md)
již dokazuje dvoutikový návrat antiperiody \((u,v,-u,-v)\),
\(u\equiv v\pmod2\), násobený \(\rho\). Zde se z tohoto známého kroku
odvozuje celá třídně úplná tříamplitudová rodina, ostré minimum účtu,
obecný proud a přesná hranice proudového čtení. Základní antiperiody ani
proud \(25\) nejsou vydávány za nový objev.

## 1. Přesná třída a úplný aparát

Pracujeme v \(O=\mathbb Z[j]\), \(j^5=1\),
\(1+j+j^2+j^3+j^4=0\), s \(\rho=j^2\).
Na úplném toru \(2\times4\) jsou všechny materiálové registry nulové.
Jediný sloupec CLK má čtyři slova

\[
x=(B+a+b,\ -B+a-b,\ B-a-b,\ -B-a+b),\qquad B,a,b\in O.
\]

Všechna ostatní slova jsou nulová. Úplný aparát má osm buněk, **32 slov
v \(O\) a jeden skutečný přepínací bit**. Čtyři mohou být obsazena;
nulové registry z úplného účtu a návratu nevynecháváme.

Tato třída je přesně množina čtyř slov s nulovým úplným součtem a stejným
zbytkem modulo \(2O\). Zpětně

\[
B=(x_0+x_2)/2,\qquad a=(x_0+x_1)/2,
\qquad b=(x_0+x_3)/2.
\]

V třídě nulového úplného součtu je shoda všech zbytků také nutná pro
přijetí všech kontaktů prvních dvou tiků. Po prvním přijatém párování
označme středy dvojic \(c,-c\) a polorozdíly \(d_1,d_2\).
Druhé párování přijme právě při \(d_1\equiv d_2\pmod2\), což je
přesně původní shoda zbytků obou dvojic. Níže uvedená formule dokazuje,
že potom přijímají všechny kontakty navždy.

Nejde o úplnou třídu všech H3 příprav: přípravy s odmítanými kontakty
či s aktivním B sem nespadají.

## 2. Původní děj, dva tiky a desetitikový úplný návrat

Při počátečním bitu \(p=0\) platí za jeden tik přesně

\[
(B,a,b,0)\longmapsto(\rho B,a,\rho b,1).
\]

Při bitu \(p=1\) platí

\[
(B,a,b,1)\longmapsto(\rho B,\rho a,b,0).
\]

Jsou to přímé dosazení do původních kontaktů C. Materiál zůstává nulový,
takže B je identita i v místech s nenulovým zářením. Proto

\[
F^2(B,a,b,p)=(\rho^2B,\rho a,\rho b,p).
\]

Každý nenulový úplný stav této třídy má nejmenší periodu deset. Bit
vylučuje lichý návrat a pětina oběhu je nejmenší nenulový návrat násobení
\(\rho\) či \(\rho^2\). Nulové pole má s ponechaným bitem periodu dvě.

V tomto omezeném, ale ne pouze jednovstupovém smyslu máme skutečný
**nativní dvoutikový nosič o dvanácti racionálních rozměrech**.
Jeho charakteristický mnohočlen je \(\Phi_5^3\), neboť každé ze tří
slov v \(O\) představuje čtyřrozměrnou racionální reprezentaci pátého
řádu. Přidání stejného konstantního slova \(A\) na všechna čtyři místa
přidá čtyři stacionární rozměry a dává
\((z-1)^4\Phi_5^3\), stejně jako plný racionální Maxwellův krok.
Samotná shoda těchto mnohočlenů neurčuje shodu místních proudů.

## 3. Úplné účty a proud

Používáme původní účty

\[
h(z)=z\bar z,\qquad q(z)=\operatorname{Tr}_{K/\mathbb Q}(h(z))/2.
\]

Ortogonalita čtyř prostorových znaménkových profilů dává úplné účty

\[
M=R=0,\qquad H=4\bigl(h(B)+h(a)+h(b)\bigr),
\qquad Q=4\bigl(q(B)+q(a)+q(b)\bigr).
\]

Každý fyzický svislý spoj orientujeme ve směru rostoucí souřadnice,
včetně závěrečného spoje \(3\to0\). Při počátečním bitu nula je
integrovaný Hermitovský proud na **každém ze čtyř spojů**

\[
W_H=5\left[a\bar b(1-\rho^{-1})+
\bar a b(1-\rho)\right],
\]

a integrovaný skalární proud

\[
\boxed{W_Q=5\operatorname{Tr}_{K/\mathbb Q}
\bigl(a\bar b(1-\rho^{-1})\bigr).}
\]

Formule plyne už z prvního kontaktu:
\(h(a-\rho b)-h(a-b)\) je jeho přesný přírůstek v cíli.
Druhý kontakt na zbývajících spojích dává totéž. V pěti dvoutikových
blocích se \(a,b\) násobí stejnou jednotkou a přírůstek se opakuje.
Složka \(B\) postupuje fází \(\rho^2\); její vlastní proud i všechny
smíšené členy s fází \(\rho\) se přes pět bloků vynulují součtem
pátých kořenů. Stejně se vynulují proudové členy konstantního pozadí A.

Místní rovnice kontinuity je nativní rovnice účtu: proud je doslova
změna \(h\) či \(q\) cílového slova při kontaktu. Není zkonstruován
zpětně z chtěného výsledku Maxwellova modelu.

## 4. Ostré minimum \(Q=16\) v této celé třídě

Pro nenulové \(z\in O\) platí \(q(z)\ge2\). Důkaz používá pět
kruhových celočíselných koeficientů \(z_i\), určených až na přičtení
stejného čísla:

\[
2q(z)=\sum_{i<j}(z_i-z_j)^2.
\]

Pokud nejsou všechny stejné, nejmenší možný součet je čtyři. Rovnosti
dosahuje přesně deset prvků \(\pm j^k\).

Nenulový proud vyžaduje současně \(a\ne0\) a \(b\ne0\). Proto

\[
Q=4(q(B)+q(a)+q(b))\ge4(0+2+2)=16.
\]

Volba \(B=0,a=b=1\) dosahuje \(Q=16\) a \(W_Q=25\), takže
jde o skutečné minimum v popsané třídě, nejen o nejmenší nalezený příklad.
Pro obecný H3 aparát s odmítanými kontakty a s aktivním B se minimum
netvrdí.

Na nejmenší dvouamplitudové slupce jsou \(a,b\in\{\pm j^k\}\).
S oběma bity jde o 200 úplných příprav. Osmdesát má nenulový skalární
proud, čtyřicet \(+25\) a čtyřicet \(-25\); zbývajících 120 má
skalární proud nula. Celkem jde o dvacet desetitikových oběhů, z toho
osm se skalární cirkulací.

Celá slupka \(Q=16\) tříamplitudové třídy navíc obsahuje přípravy
s nenulovým B a právě jednou z amplitud a,b. Má dohromady **600 úplných
stavů**, tedy 60 desetitikových oběhů: osm s nenulovým skalárním tokem
a 52 s nulovým. Tento výčet je úplný: jediné rozdělení
\(q(B)+q(a)+q(b)=4\) je \(2+2+0\). Hodnota \(q(z)=4\) není
v \(O\) možná; má-li pětice koeficientů rozsah alespoň dvě,
\(\sum_{i<j}(z_i-z_j)^2\ge10\), zatímco při rozsahu jedna dává
počet vyšších koeficientů k hodnoty \(q=k(5-k)/2\), tedy jen 2 či 3.

### Stejné úplné účty, jiný relativně fázový proud

Ponechme \(B=0,a=1,b=\rho^k,p=0\). Všech pět příprav má přesně

\[
(M,R,H,Q)=(0,0,8,16).
\]

Přesto se jejich skutečný integrovaný proud na každém fyzickém spoji liší:

| \(k\) | \(W_H\) | \(W_Q\) |
|---:|---|---:|
| 0 | \(5(2+\phi)\) | 25 |
| 1 | \(5(1-2\phi)\) | 0 |
| 2 | 0 | 0 |
| 3 | \(5(-1+2\phi)\) | 0 |
| 4 | \(-5(2+\phi)\) | −25 |

Nula skalárního proudu tedy nemusí znamenat nulu úplného Hermitovského
proudu. Všechna pole se přesně vrátí po deseti ticích bez doplnění zásob.

## 5. Co přesně vylučuje malý torus \(2\times2\)

Při nulovém materiálu je B identita. Na toru \(2\times2\) se každá
kolej v obou paritách setkává se stejnou neuspořádanou dvojicí míst;
mění se pouze orientace označeného fyzického spoje. Odmítnutá dvojice
zůstává navždy stejná, přijatá podléhá stále témuž kontaktu C řádu pět.

V deseti ticích projde každý z obou orientovaných spojů všemi pěti
fázemi kontaktu, neboť dvě je invertibilní modulo pět. Součet změn účtu
na každém spoji se proto teleskopicky vynuluje. **Na této celé třídě
toru \(2\times2\) je integrovaná desetitiková cirkulace nulová**, i když
jednotlivé mezikrokové přesuny mohou být nenulové.

To nevylučuje torus \(2\times2\) s aktivním B. Pro ten nebyla provedena
úplná klasifikace.

## 6. Přesná překážka k šesti Maxwellovým tokům

Jeden čtyřkruh má při úplném návratu stejný integrovaný proud na každém
spoji. Jeho celý skalární tok tedy leží v jednorozměrném racionálním
prostoru. Při ponechání úplného \(H\in\mathbb Q(\phi)\) má obal
dimenzi dvě; obě dimenze se v tabulce výše skutečně realizují.

Maxwellovy periodické toky mají šest nezávislých racionálních směrů již
na minimální slupce. Proto **žádné pevné lineární čtení skutečných
integrovaných proudů jediného kruhu** nemůže zachovat všech šest.
Zde mají oba operátory řád pět, a jsou tedy nad racionálními čísly
poloprosté. Společný mnohočlen \(\Phi_5^3\) proto skutečně dává
racionální dynamickou konjugaci; pro proudovou shodu však nestačí.

Tento rozměrový závěr nevylučuje čtení celého stavu, více proudových
kanálů, další incidenci ani aktivně reagující aparát. Vymezuje přesně
jednokruhový proudový pokus.

## 7. Souvislost s #2354 a nezávislá kontrola šesti kruhů

[#2354, přesný stav
57924e836ed59a9539c5d1dbaf9cfb13bfa34382](https://github.com/mathorn1973/twist-j/blob/57924e836ed59a9539c5d1dbaf9cfb13bfa34382/probes/P-H3-RELATIONAL-SUPPORT-1/PROOF-TWO-AXIS.md)
již dodává kauzální obousměrný vliv CLK a CORR přes skutečné B.
Jeho \(4\times4\) rodiny však mají účty \(Q=320,480,480\) a nejmenší
periody \(14,12,12\): aktivní B vkládá obnovovací tiky s odmítnutými C.
To poskytuje cenný mechanismus interakce, ale nezachovává náš pevný
dvoutikový postup. Portově rozlišený graf má dvě oddělené složky;
ztotožnění portů v neaktivních kříženích by přidalo neexistující přechody.

Samostatně byl vlastním pětikoeficientovým H3 kódem zkontrolován nový
šestikruhový proudový svědek kolegy, před čtením jeho implementace.
Na toru \(4\times4\) jsou kanály v pořadí
\((01,\delta_1),(01,\delta_2),(02,\delta_1),(02,\delta_2),
(12,\delta_1),(12,\delta_2)\), první čtyři v řádcích CORR a poslední
dva ve sloupcích CLK. Vždy \(b=g_j\); první typ má \(a=Jg_i\),
druhý \(a=-jg_i\).

Celý aparát má 64 slov v \(O\) a bit. Jeho účet je přesně

\[
H=8(\Theta+1)h(g_0)+4(\Theta+3)h(g_1)+16h(g_2),
\quad Q=\operatorname{Tr}(H)/2,\quad\Theta=2-\phi.
\]

| Maxwellův vstup | Úplný nativní účet \(H\) | \(Q\) | Šest skutečných skalárních proudů |
|---|---|---:|---|
| Uživatelův \(E=12\) | \(272+176\phi\) | 720 | \((-200,200,0,0,0,0)\) |
| Minimální \(E=4\) | \(208+16\phi\) | 432 | \((0,-100,0,-100,0,100)\) |

V obou případech byly nezávisle zkontrolovány všechny celé stavy i C/B
řezy deseti skutečných tiků, účty, přesné inverze a místní kontinuita.
Každý uvedený proud protéká všemi čtyřmi spoji příslušného kruhu.
Všechny ostatní skalární proudy jsou nulové. Nejmenší úplná perioda je
deset a všechny B zůstávají identitou, takže křížení neposkytují
nativní míchání. Cena \(Q\) je doložena a není totožná s Maxwellovou
energií \(E\).

## Ověřovací soubory a rozsah

`verify_c_ring.py` obsahuje samostatnou pětikoeficientovou implementaci
kruhové aritmetiky a celého H3 kroku. Ověřuje všech 600 příprav slupky Q=16,
smíšené tříamplitudové příklady, dvanáct racionálních bázových vstupů a
49 dvojrozměrných malých kontrol. Obecné výroky a minima mají výše
uvedené algebraické důkazy; konečné kontroly nejsou vydávány za úplný
výčet všech H3 polí.

`verify_six_ring_witnesses.py` kontroluje nezávisle oba šestikruhové
svědky; volbou `--witness energy12` či `--witness energy4` lze spustit
jen jednoho. Nevkládá do nativního pravidla žádné čtení ani
vnější volbu kontaktu. Kód používá pouze standardní knihovnu a všechny
kontroly skončily s návratovým kódem nula.

Nativní zdroj příprav, úplný nativní aparát odvozující Maxwellovo čtení,
shoda jednotlivých místních energetických bilancí, generování prostorových
ploch a fyzikální přijetí nejsou těmito výsledky dodány.
