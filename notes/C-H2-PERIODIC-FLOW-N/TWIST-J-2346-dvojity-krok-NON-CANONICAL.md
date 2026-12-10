# TWIST-J: dvojitý krok, úplná klasifikace oběhů a přesný most do H3

**NON-CANONICAL · 10. prosince 2026**

Matematický rozbor konkrétního modelu z PR #2346, s vlastním ověřovacím kódem a s návazností na #2358 a #2360. Výsledek vznikl jako otevřený rozbor již známého nálezu, nikoli jako předem zaregistrovaná veřejná zkouška. Žádné tvrzení zde nezískává autoritu Kánonu.

## 1. Výsledek

Původní nález je správný. Pro \(h=2\) má dvanáctirozměrný dynamický sektor charakteristický mnohočlen \(\Phi _5^3\), na celém šestnáctirozměrném prostoru platí \(T_2^5=I\) a zadaný stav vytváří pět celočíselných stavů se stálou modelovou energií \(12\). Uvedený první řádek integrovaného toku vychází přesně.

Rozbor přidává pět výsledků:

1. **Krok \(h=2\) je jediný kladný racionální krok dané Cayleyovy rodiny, který připouští nenulový periodický dynamický stav.** Totéž platí, požadujeme-li nenulovou dynamickou trajektorii, která zůstává navždy celočíselná.
2. **Všechny oběhy a jejich toky lze přesně parametrizovat.** Celočíselné oběhy tvoří invariantní mříž indexu \(256\). Všechny racionální či reálné toky tvoří šestirozměrný prostor uvnitř patnáctirozměrného prostoru incidenčních cyklů.
3. **Nejmenší celočíselná modelová energie je \(4\), také při nenulovém toku.** Nejnižší slupka má \(420\) stavů, tedy \(84\) oběhů o pěti krocích; \(24\) z nich má nenulový tok.
4. **Nenulový tok vyžaduje alespoň \(15\) z původních \(16\) souřadnic aktivních během oběhu.** Toto minimum platí při libovolné energii, i nad reálnými čísly. Nejmenší příklad jej dosahuje.
5. **Existuje přesné globální kódování dynamiky do dvou skutečných tiků nezměněného H3.** Na toru \(2\times2\) stačí tři protilehlé radiativní dvojice. Lze přenést i celkovou kladnou kvadratickou energii. Jejich nativní místní energetické toky však zůstávají nulové. Přenos nenulového incidenčního toku tím zajištěn není.

Poslední bod určuje hranici výsledku. Máme přesný most mezi přechody stavů, včetně varianty zachovávající celkovou energii po jednom pevném přepočtu. Zatím nemáme odvozenou shodu místního přenosu energie, nativní přípravu tohoto kódování, výběr prostorové topologie ani fyzikální výklad elektromagnetismu.

## 2. Přesné zdroje a rozsah

| Zdroj | Přečtená revize | Použití |
|---|---|---|
| [PR #2346](https://github.com/mathorn1973/twist-j/pull/2346) | 464e7af7142d40ced87e09fb61d5cb88d148f8a2 | Matice \(D_2,D_3\), jednotkové hmotové formy a Cayleyův krok |
| [PR #2358](https://github.com/mathorn1973/twist-j/pull/2358) | 289d3280b27e9b86b6837906766e65812d010d1b | Skutečné návratové operace H3, úplné účty a proudící čtyřmístný profil |
| [PR #2360](https://github.com/mathorn1973/twist-j/pull/2360) | 62d2bd4c75e0f9d89b1c874c96fd101e944181b7 | Doslovný zákon H3, dvoutiková parita, vnitřní příkazy a omezení výběru |
| [Veřejný main](https://github.com/mathorn1973/twist-j/tree/aec3b579fe6ec3c77d44a555bc2f773017ded43f) | aec3b579fe6ec3c77d44a555bc2f773017ded43f | Autoritativní základ: Public Canon v119 |

Přečtené konkrétní soubory:

- [#2346: model a důkaz místních bilancí](https://github.com/mathorn1973/twist-j/blob/464e7af7142d40ced87e09fb61d5cb88d148f8a2/probes/P-INTEGER-POINCARE-2/PROOF-B.md).
- [#2346: přesné vstupní matice a původní výsledek](https://github.com/mathorn1973/twist-j/blob/464e7af7142d40ced87e09fb61d5cb88d148f8a2/probes/P-INTEGER-POINCARE-2/EXPECTED.txt).
- [#2358: důkaz nativních operací](https://github.com/mathorn1973/twist-j/blob/289d3280b27e9b86b6837906766e65812d010d1b/probes/P-H3-NATIVE-OPERATION-PAIR-1/PROOF-NATIVE.md).
- [#2360: zákon, přípravy a jejich omezení](https://github.com/mathorn1973/twist-j/blob/62d2bd4c75e0f9d89b1c874c96fd101e944181b7/probes/P-H3-INTERNAL-PROGRAM-JUNCTION-1/PROOF-NATIVE.md).

Před výpočty byl ověřen aktuální veřejný základ, jeho předkové a úspěšné požadované kontroly. Soubor Kánonu měl přesně \(1\,668\,531\) bytů a SHA-256:

    3e88ebe52bafbcb521285dbe8ce907ee3324975c1563791575d7aa5d89b77b3d

Zde se znovu nedokazuje geometrické sestavení 600-buňky ani její topologická identifikace. Nové ověření začíná u přesně uvedených incidenčních matic. Také úplné starší výčty všech příprav z #2358 a #2360 nejsou vydávány za nové běhy této práce: nově se kontrolují konkrétní odvozené konstrukce a jejich souvislost s nezměněným zákonem.

## 3. Model a dvě odlišné velikosti nosiče

Pišme \(C=D_2\):

\[
C=
\begin{pmatrix}
1&1&1&1&1&0&0&0&0&0\\
0&0&1&0&1&1&1&1&0&0\\
-1&-1&0&0&0&0&1&1&1&0\\
0&-1&0&0&-1&-1&0&0&1&1\\
1&0&0&1&0&-1&0&-1&0&1\\
0&0&1&1&0&0&1&0&1&1
\end{pmatrix}.
\]

Druhá vazební matice je

\[
D_3=
\begin{pmatrix}
-1&-1&0&0&0\\
0&0&-1&-1&0\\
1&0&1&0&0\\
0&0&0&1&-1\\
0&1&0&0&1\\
-1&0&0&1&0\\
0&-1&0&-1&0\\
0&0&-1&0&-1\\
-1&0&0&0&1\\
0&1&-1&0&0
\end{pmatrix}.
\]

Platí \(CD_3=0\), \(\operatorname{rank}C=6\), \(\operatorname{rank}D_3=4\), zatímco \(D_1=0\). Prvních šest sloupců \(C\) má determinant \(1\) nebo \(-1\). Z toho plyne i celočíselná, nikoli pouze racionální rovnost

\[
\ker_{\mathbb Z}D_3^T=C^T\mathbb Z^6.
\]

Model má stav \(x=(e,b)\), kde \(e\) má šest a \(b\) deset souřadnic. Definujeme

\[
A=\begin{pmatrix}0&C\\-C^T&0\end{pmatrix},\qquad
T_h=(I-hA/2)^{-1}(I+hA/2),\qquad
E(x)=\frac{\lVert e\rVert^2+\lVert b\rVert^2}{2}.
\]

Je nutné rozlišovat:

| Nosič | Rozměr nad \(\mathbb Q\) | Statické stavy |
|---|---:|---|
| Celý souřadnicový prostor \(\mathbb Q^6\oplus\mathbb Q^{10}\) | 16 | \((0,b_0)\), \(Cb_0=0\), rozměr 4 |
| Nosič s vazbami \(\mathcal V=\{(e,b):D_3^Tb=0\}\) | 12 | Jen nula |

Slovo „energie“ zde označuje uvedenou kvadratickou formu s dodanými jednotkovými hmotovými formami. Její fyzikální význam není předpokladem ani výsledkem tohoto výpočtu.

## 4. Proč je při \(h=2\) všechno periodické

Položme

\[
S=CC^T,\qquad R=\frac{S-5I}{2}.
\]

Matice \(R\) je celočíselná:

\[
R=
\begin{pmatrix}
0&1&-1&-1&1&1\\
1&0&1&-1&-1&1\\
-1&1&0&1&-1&1\\
-1&-1&1&0&1&1\\
1&-1&-1&1&0&1\\
1&1&1&1&1&0
\end{pmatrix},
\qquad R^2=5I.
\]

Proto

\[
S^2-10S+5I=0,\qquad
\chi_S(t)=(t^2-10t+5)^3.
\]

Pro \(h=2\), dále \(T=T_2\), dává přesný výpočet

\[
\boxed{T^5=I},\qquad
\boxed{\chi_T(z)=(z-1)^4(z^4+z^3+z^2+z+1)^3}.
\]

Na \(\mathcal V\) zbývá právě \(\Phi_5^3\). Současně \(T^TT=I\), vazby jsou zachovány a inverzní přechod dostaneme změnou znaménka \(A\).

**Úplná klasifikace nejmenších period:** statické stavy celého prostoru mají periodu \(1\); každý ostatní stav má periodu \(5\). Na \(\mathcal V\) má každý nenulový stav periodu \(5\). Platí to nad \(\mathbb Q\) i nad \(\mathbb R\).

### Dvojitý parametr není dvojí jednotkový krok

\[
\boxed{T_2\ne T_1^2.}
\]

Například při číslování souřadnic od nuly:

\[
(T_2)_{00}=-\frac14,\qquad
(T_1^2)_{00}=-\frac{919}{3721}.
\]

Původní negativní závěr #2346 pro přesně zmrazený krok \(h=1\) tedy zůstává správný. Jeho dynamický charakteristický mnohočlen má tvar

\[
\left(z^4-\frac{44}{61}z^3+\frac{46}{61}z^2-\frac{44}{61}z+1\right)^3.
\]

Zde zkoumáme jiný člen předem přesně vymezené rodiny, nikoli opravu původního výpočtu.

### Jedinečnost kladného racionálního kroku

Pro vlastní čísla \(S\), \(\lambda_\pm=5\pm2\sqrt5\), a \(t=h^2/4\) je kosinus úhlu Cayleyova kroku

\[
\cos\theta=\frac{1-t\lambda}{1+t\lambda}.
\]

Při racionálním \(h\) leží v \(\mathbb Q(\sqrt5)\). Je-li některý dynamický mód periodický, je jeho vlastní hodnota kořenem jednotky řádu \(m\). Reálné cyklotomické pole má stupeň nejvýše dva, tedy \(\varphi(m)\le4\). Úplný seznam je

\[
m=1,2,3,4,5,6,8,10,12.
\]

Konečný kladný krok vylučuje \(m=1,2\). Racionální kosiny řádů \(3,4,6\) by vyžadovaly racionální \(t\lambda\), což není možné. Řády \(8,12\) vyžadují jiná kvadratická pole, \(\mathbb Q(\sqrt2)\) a \(\mathbb Q(\sqrt3)\).

Zbývá řád \(5\), který při racionálním \(t\) dává \(t=1\), a řád \(10\), který dává \(t=1/5\). Druhý případ by vyžadoval \(h=2/\sqrt5\), tedy neracionální krok. Dostáváme

\[
\boxed{h\in\mathbb Q_{>0}:\quad
\text{nenulová periodická dynamická trajektorie existuje právě při }h=2.}
\]

Navíc každá navždy celočíselná trajektorie má při zachované kladné energii jen konečně mnoho možných stavů. Musí se opakovat; invertibilita pak zaručí periodicitu už od počátku. Proto \(h=2\) v této rodině vynucuje i požadavek jediného nenulového, navždy celočíselného dynamického děje.

Tato podmíněná věta vybírá krok uvnitř dodaného modelu. Sama neodvozuje z H3 jeho incidenční matice, hmotové formy nebo fyzikální čas.

## 5. Přepočet původního příkladu

Zadaný počátek

\[
e_0=(2,0,0,0,0,0),\qquad
b_0=(0,0,2,0,2,2,2,2,0,0)
\]

má následující úplný oběh:

| \(n\) | \(e_n\) | \(b_n\) |
|---:|---|---|
| 0 | \((2,0,0,0,0,0)\) | \((0,0,2,0,2,2,2,2,0,0)\) |
| 1 | \((0,2,1,0,-1,0)\) | \((0,-1,-2,-1,-2,-1,-1,-2,-1,1)\) |
| 2 | \((-2,-2,-2,1,2,-1)\) | \((0,1,1,1,1,1,1,0,0,0)\) |
| 3 | \((1,3,1,-2,-1,2)\) | \((-1,0,0,0,0,0,0,1,1,-1)\) |
| 4 | \((-1,-3,0,1,0,-1)\) | \((1,0,-1,0,-1,-2,-2,-1,0,0)\) |

V šestém řezu je opět počátek. Každý řez splňuje \(D_3^Tb_n=0\) a

\[
E(x_n)=12.
\]

Tok jedné vazby za jeden dvojitý krok musí obsahovat faktor \(h=2\):

\[
j_{ij}^{(n)}=2C_{ij}\bar e_i^{(n)}\bar b_j^{(n)},\qquad
\bar e=\frac{e_{n+1}+e_n}{2},\quad
\bar b=\frac{b_{n+1}+b_n}{2}.
\]

Pak přesně platí místní bilance

\[
\frac{e_{n+1,i}^2-e_{n,i}^2}{2}=\sum_jj_{ij}^{(n)},\qquad
\frac{b_{n+1,j}^2-b_{n,j}^2}{2}=-\sum_ij_{ij}^{(n)}.
\]

Integrovaný tok za celý oběh je

\[
\mathcal F=
\begin{pmatrix}
1&-3/2&1&-3/2&1&0&0&0&0&0\\
0&0&-1&0&-1&3/2&3/2&-1&0&0\\
-1/2&1&0&0&0&0&-1&1/2&0&0\\
0&1/2&0&0&0&-1/2&0&0&-3/2&3/2\\
-1/2&0&0&1&0&-1&0&1/2&0&0\\
0&0&0&1/2&0&0&-1/2&0&3/2&-3/2
\end{pmatrix}.
\]

Všech šest řádkových a všech deset sloupcových součtů je nula. Matice je nenulová, s hodností \(5\).

## 6. Úplná klasifikace celočíselných trajektorií

Tvrzení \(T^5=I\) neznamená, že libovolný celočíselný počátek zůstává celočíselný. Matice \(T\) má jmenovatel \(4\); dokonce každá položka \(4T^k\), \(k=1,2,3,4\), je \(1\) nebo \(-1\).

Na celém prostoru je přesná odpověď

\[
\Lambda_{\rm full}=
\{x\in\mathbb Z^{16}:(4T^k)x\equiv0\pmod4,\ k=1,2,3,4\}.
\]

Platí

\[
[\mathbb Z^{16}:\Lambda_{\rm full}]=256,\qquad
\mathbb Z^{16}/\Lambda_{\rm full}\simeq
\mathbb Z/4\oplus(\mathbb Z/2)^6.
\]

Na nosiči s vazbami je popis kratší. Jednoznačně pišme \(b=C^Tp\). V souřadnicích \((e,p)\) je krok

\[
U=\frac14
\begin{pmatrix}
-I-R&5I+R\\
R-3I&-I-R
\end{pmatrix}.
\]

Označme

\[
D_6=\{z\in\mathbb Z^6:\sum_i z_i\text{ je sudý}\}.
\]

Potom všechny a pouze celočíselné trajektorie splňující vazby vzniknou z

\[
\boxed{e,q\in D_6,\quad p=e+2q,\quad b=C^Tp.}
\]

Je to mříž indexu \(256\) v \(\mathbb Z^6\oplus C^T\mathbb Z^6\). Ekvivalentní podmínky jsou

\[
p\equiv e\pmod2,\qquad
\sum_ie_i\equiv0\pmod2,\qquad
\sum_i(e_i+p_i)\equiv0\pmod4.
\]

Pro dostatečnost lze přímo dosadit:

\[
e'=e+\frac{5I+R}{2}q,\qquad
q'=-e-\frac{3I+R}{2}q.
\]

Protože \(R\equiv\mathbf1\mathbf1^T-I\pmod2\), oba výsledky jsou celé. Sloupcové součty \(R\) jsou \(1,1,1,1,1,5\), z čehož plyne i zachování sudých součtů.

Úplnost ověřují dvě samostatné metody: index této podmříže je \(256\), a úplný výčet řešení čtyř kongruencí modulo \(4\) dává tentýž index. Ověřovač počítá všechny binární zbytky a jejich zdvihy modulo \(4\), bez desetinné aritmetiky a bez knihovního Smithova algoritmu. Jediný faktor řádu \(4\) a šest faktorů řádu \(2\) vyplývají také z hodnosti modulo \(2\) a z řádu podílu.

## 7. Přesný vzorec pro všechny integrované toky

Pro libovolný počátek celého prostoru položme

\[
u=e,\qquad v=Cb,\qquad Z=uv^T-vu^T,
\]
\[
\Xi(x)=\frac{105I-11S}{32}
\left(Z+\frac15RZR\right).
\]

Pak

\[
\boxed{\mathcal F(x)=C\odot\bigl(\Xi(x)C\bigr),}
\]

kde \(\odot\) znamená součin odpovídajících položek.

Je to úplná kvadratická identita. Ověřovač porovnává všech \(136\) nezávislých kvadratických koeficientů na šestnáctirozměrném prostoru se součtem pěti skutečných přechodů.

### Proč je tok uzavřený

\[
\Xi^T=-\Xi,\qquad \Xi S=S\Xi.
\]

Sloupcové součty \(\mathcal F\) jsou diagonálou antisymetrické matice \(C^T\Xi C\). Řádkové součty jsou diagonálou \(\Xi S\), rovněž antisymetrické. Obě diagonály mizí. Je to algebraický důkaz nezávislý na teleskopickém sečtení místních bilancí.

Statická složka \(b_{\rm stat}\in\ker C\) nemá na integrovaný tok vliv. Její příspěvek v pěti krocích zmizí, protože \(\sum_n\bar e_n=0\).

### Šest rozměrů a úplnost

Prostor

\[
\mathcal K=\{\Xi\in M_6(\mathbb Q):\Xi^T=-\Xi,\ \Xi S=S\Xi\}
\]

má dimenzi \(6\). Mapa

\[
\Xi\longmapsto C\odot(\Xi C)
\]

je prostá. Přesný malý certifikát: v celé bázi nalezené ověřovačem mají výstupní souřadnice \(\mathcal F_{00},\mathcal F_{01},\mathcal F_{02},\mathcal F_{03},\mathcal F_{12},\mathcal F_{15}\) determinant \(-1\).

**Každý bod tohoto šestirozměrného prostoru nad \(\mathbb Q\) je tokem jediné racionální trajektorie.** Nad \(\mathbb R\) platí totéž. Nejde pouze o lineární obal toků různých trajektorií.

Důvod: oba vlastní prostory \(S\) mají dimenzi tři. V každém z nich je tok antisymetrickým součinem dvou amplitud. V dimenzi tři je každý bivektor rozložitelný na takový součin. Nad \(\mathbb Q\) se obě sdružené složky spojí do trojrozměrného prostoru nad \(\mathbb Q(\sqrt5)\), kde násobení \(\sqrt5\) znamená \(R\). Racionální skalární součin je stopou nesingulární symetrické formy

\[
g_K(a,b)=\frac12
\left(a^Tb+\frac{\sqrt5}{5}(Ra)^Tb\right).
\]

Operátor \((Z+RZR/5)/2\) je právě \(y\mapsto e\,g_K(v,y)-v\,g_K(e,y)\). Rozložitelnost v dimenzi tři a nenulová skalární váha \((105I-11S)/16\) dávají tvrzení. Zvolený racionální \(v\) lze vždy realizovat \(b=C^TS^{-1}v\).

Incidenční graf má \(16\) uzlů a \(30\) vazeb a je souvislý. Jeho prostor cyklů má dimenzi \(30-16+1=15\). Pouhé nulové řádkové a sloupcové součty proto nestačí: dynamika vybírá šestirozměrný podprostor.

### Kdy přesně tok mizí

Pro racionální stavy:

\[
e=0\ \Longrightarrow\ \mathcal F=0,
\]
\[
\boxed{e\ne0:\quad
\mathcal F=0\ \Longleftrightarrow\
Cb\in\operatorname{span}_{\mathbb Q}\{e,Re\}.}
\]

Nad reálnými čísly je ekvivalentní podmínkou lineární závislost dvojic \(P_\pm e,P_\pm Cb\) v obou vlastních prostorech \(S\).

Tok tedy závisí na vzájemné fázi amplitud uvnitř stejné frekvenční složky. Smíšené členy mezi oběma různými frekvencemi se za pět kroků vyruší. Samotná periodicita nenulový oběhový tok nezaručuje.

Platí také:

- posun počátečního řezu po oběhu nemění \(\mathcal F\);
- změna \(x\mapsto-x\) nemění \(\mathcal F\);
- obrácení času \((e,b)\mapsto(e,-b)\) mění \(\mathcal F\) na \(-\mathcal F\);
- násobení stavu číslem \(r\) násobí energii i tok \(r^2\);
- tok součtu dvou stavů obecně obsahuje jejich křížové členy.

### Celočíselné toky

Úplnou parametrizaci dává předchozí vzorec spolu s \(e,q\in D_6\), \(p=e+2q\), \(b=C^Tp\). Toky jsou půlcelé. Každý racionální směr toku lze realizovat celočíselným oběhem po společném vyčištění jmenovatelů všech pěti stavů; tok se přitom násobí čtvercem měřítka.

Zde se netvrdí, že každá půlcelá šestice je bez dalšího škálování tokem celočíselné trajektorie. Rovněž se nepředpokládá, že množina celočíselně realizovaných toků je aditivní mříž.

## 8. Nejmenší celočíselné oběhy

### Energetické minimum na nosiči s vazbami

\[
\boxed{E_{\min}=4.}
\]

Platí pro každý nenulový celočíselný oběh a stejné minimum lze dosáhnout s nenulovým integrovaným tokem.

| Oběhy na nejnižší hladině \(E=4\) | Počet stavů | Počet oběhů o pěti krocích |
|---|---:|---:|
| Nulový integrovaný tok | 300 | 60 |
| Nenulový integrovaný tok | 120 | 24 |
| Celkem | 420 | 84 |

**Úplnost výčtu:** matice \(4T^k\) mají pouze položky \(\pm1\). Podmínky celočíselnosti lze převést na binární kód s \(512\) slovy a jednou další kongruencí modulo \(4\). Přesný polynom vah tohoto kódu je

\[
1+20z^4+160z^6+150z^8+160z^{10}+20z^{12}+z^{16}.
\]

Při kvadratické normě nejvýše \(8\) jsou možné jen souřadnice \(0,\pm1,\pm2\). Ověřovač vyčerpá všechny přípustné parity, všechna znaménka a všechna umístění dvojek, poté aplikuje vazby \(D_3^Tb=0\). Při normách \(1,\ldots,7\) nezbude žádný stav; při normě \(8\) jich zbude \(420\). Nejde o hledání s nezdůvodněným dosahem.

### Nejmenší konkrétní oběh s tokem

Zvolme

\[
w=(e,b),\qquad
e=(-1,0,-1,0,1,-1),\quad
b=(-1,0,0,-1,-1,1,0,0,0,0).
\]

Jeho pět stavů:

| \(n\) | \(e_n\) | \(b_n\) |
|---:|---|---|
| 0 | \((-1,0,-1,0,1,-1)\) | \((-1,0,0,-1,-1,1,0,0,0,0)\) |
| 1 | \((-1,1,0,0,-1,1)\) | \((0,1,1,1,0,0,0,0,1,0)\) |
| 2 | \((1,-1,-1,0,0,1)\) | \((0,0,-1,0,0,-1,-1,0,0,-1)\) |
| 3 | \((0,-1,1,0,-1,-1)\) | \((0,-1,0,0,1,0,1,1,0,0)\) |
| 4 | \((1,1,1,0,1,0)\) | \((1,0,0,0,0,0,0,-1,-1,1)\) |

V každém řezu je osm položek \(\pm1\), tedy energie \(4\). Integrovaný tok je

\[
\mathcal F(w)=\frac12
\begin{pmatrix}
3&-4&-3&0&4&0&0&0&0&0\\
0&0&3&0&-4&4&0&-3&0&0\\
-3&4&0&0&0&0&3&0&-4&0\\
0&0&0&0&0&0&0&0&0&0\\
0&0&0&-3&0&-4&0&3&0&4\\
0&0&0&3&0&0&-3&0&4&-4
\end{pmatrix}.
\]

### Šest nejmenších proudových směrů

Dvanáct různých nenulových toků na hladině \(E=4\) tvoří šest dvojic \(\pm F_i\), \(i=0,\ldots,5\). Každé \(F_i\) má nulový elektrický řádek \(i\); z dvojice znamének volíme to, jehož první nenulový prvek při čtení po řádcích je kladný.

Těchto šest matic je lineárně nezávislých a tvoří bázi celého prostoru racionálních toků. Každé nenulové matici odpovídá deset nejmenších stavů, tedy dva oběhy lišící se celkovým znaménkem.

Původní tok s energií \(12\) má zvlášť jednoduchý rozklad:

\[
\boxed{\mathcal F_{\rm původní}=F_2-F_3+F_4-F_5.}
\]

Indexy jsou od nuly. Při číslování elektrických řádků od jedné jde o \(F_3-F_4+F_5-F_6\). Tato rovnost matic netvrdí, že se energie původního stavu musí sčítat z energií čtyř nezávislých příprav.

## 9. Co přesně znamená „nejmenší aparát“

### Minimum původních aktivních souřadnic

Nenulový tok na \(\mathcal V\) vyžaduje nejméně \(15\) z původních \(16\) souřadnic, které jsou někdy během oběhu nenulové. Platí to i pro libovolně velké reálné amplitudy.

Důkaz je konečný a přesný. V parametrizaci \(x=(e,C^Tp)\) uložíme, aby dvě z původních souřadnic byly nula ve všech čtyřech prvních řezech. Pátý je jejich záporným součtem. Pro každou ze \(120\) dvojic souřadnic má soustava hodnost \(8\), a zbývá čtyřrozměrný invariantní prostor. Dvojice dávají \(45\) různých jader: patnáct se čtyřmi trvale nulovými souřadnicemi a třicet se dvěma.

Na každém jádře mizí celá kvadratická toková mapa. Ověřovač kontroluje bázi a všechny součty dvojic bázových vektorů; tím vyčerpá všechny koeficienty kvadratických forem. Každý oběh používající nejvýše \(14\) původních souřadnic proto má nulový tok.

Příklad \(w\) používá \(15\) souřadnic a minimum dosahuje. Pouze elektrická souřadnice s indexem \(3\) zůstává nulová. Počet současně nenulových souřadnic v jediném řezu je jiná optimalizační otázka; její obecné minimum se zde neurčuje.

### Minimum racionálního lineárního nosiče jednoho oběhu

Každý nenulový racionální stav z \(\mathcal V\) generuje pod \(T\) právě čtyřrozměrný cyklický prostor: jeho minimálním mnohočlenem je ireducibilní \(\Phi_5\). Rozměr \(4\) je proto dolní mez i dosažené minimum.

Pro \(W_+=[w,Tw,T^2w,T^3w]\) platí

\[
TW_+=W_+
\begin{pmatrix}
0&0&0&-1\\
1&0&0&-1\\
0&1&0&-1\\
0&0&1&-1
\end{pmatrix},
\qquad
W_+^TW_+=10I_4-2\mathbf1\mathbf1^T.
\]

Jeden oběh jako konečný automat potřebuje přesně pět stavů. Celý dynamický lineární nosič potřebuje dvanáct racionálních souřadnic. Tyto počty nelze zaměnit s počtem prostorových míst či s cenou přípravy a odečtu.

### Minima bez vazeb jsou jiná

| Úloha na celém celočíselném prostoru \(\mathbb Z^{16}\) | Nejmenší energie |
|---|---:|
| Nenulový oběh periody \(1\) nebo \(5\) | 2 |
| Nenulový dynamický oběh periody \(5\) | 2 |
| Nenulový integrovaný tok | 3 |

Při \(E=2\) je deset statických a \(150\) dynamických stavů; všechny mají nulový tok. Při \(E=3\) je dvacet statických, \(1500\) dynamických s nulovým tokem a \(3600\) dynamických s nenulovým tokem. Žádný z těchto stavů nesplňuje vazby. Proto se tato čísla nemohou použít jako zlepšení minima \(E=4\) v původním modelu s vazbami.

## 10. Přesná nativní konstrukce v H3

Nativní zde znamená **nezměněný zákon H3** z uvedených veřejných zdrojů. Jeho ztotožnění s úplným autonomním nativním \(U\), včetně jeho hodin, zůstává samostatnou povinností.

### Nejmenší přípustný torus a všechny jeho prostředky

Zákon H3 připouští sudé rozměry \(n_x,n_y\ge2\). Zvolme tedy \(2\times2\). Celý nosič má:

- čtyři buňky;
- čtyři slova z \(\mathcal O=\mathbb Z[j]\) na buňku, tedy \(16\) slov a \(64\) celočíselných koeficientů;
- jeden párovací bit \(p\in\{0,1\}\).

Všechny materiálové souřadnice položíme rovny nule. Do dvou vodorovných dvojic CORR a jedné svislé dvojice CLK vložíme

\[
(g_1,-g_1),\qquad(g_2,-g_2),\qquad(g_3,-g_3).
\]

Zbývající dvojice CLK i ostatní slova jsou nulová. Máme šest obecně nenulových slov a dvanáct nezávislých celočíselných koeficientů. Nulová slova i bit zůstávají součástí úplného stavu.

Každý kontakt C na protilehlé dvojici je přijat: rozdíl je \(2g\). Při \(\rho=j^2\) dává přesně

\[
(g,-g)\longmapsto(\rho g,-\rho g).
\]

Na straně délky dva druhé párování obrátí konce stejné dvojice. Kontakt je vůči výměně konců symetrický, takže jde o tutéž operaci bez přidaného přepínače nebo zdvojeného kontaktu.

Místní operace B je vždy identitou, protože obě materiálová slova jsou nula. Její vlastní paritní podmínka může odmítnout; i když je splněna, nulový materiálový rozdíl vyloučí obě aktivní rezonance. **Tvrzení o přijetí všech kontaktů se týká C, nikoli všech podmínek B.**

Jeden skutečný tik násobí každé \(g_i\) číslem \(\rho\) a přepne bit. Dva tiky bit obnoví a dají

\[
g_i\longmapsto\rho^2g_i=j^4g_i.
\]

Pro nenulovou trojici \(g\) má úplný stav nejmenší periodu \(10\) jednotlivých tiků; v řezech po dvou ticích je perioda \(5\). Při nulové trojici se pole nemění a samotný párovací bit má periodu \(2\).

Úplné účty jsou

\[
M=0,\qquad R_{\rm rad}=0,\qquad
H=2\sum_i g_i\bar g_i,\qquad
Q_{\rm H3}=2\sum_iq(g_i),
\]

kde pro čtyři koeficienty slova platí

\[
q(a_0+a_1j+a_2j^2+a_3j^3)
=\frac{5\sum_i a_i^2-(\sum_i a_i)^2}{2}.
\]

Žádné slovo se během děje nepřipravuje znovu ani nedoplňuje.

### Celý dvanáctirozměrný dynamický sektor

Pro jednotkové elektrické vektory \(a_0,a_1,a_2\) sestrojme celočíselnou matici

\[
P=[\,4T^{-k}a_i\,]_{\ i=0,1,2;\ k=0,1,2,3}.
\]

Má rozměr \(16\times12\) a hodnost \(12\). Označíme-li pravidelnou čtyřrozměrnou matici násobení \(j^4\) jako \(M_{j^4}\), platí

\[
TP=P\,\operatorname{diag}(M_{j^4},M_{j^4},M_{j^4}).
\]

Z konkrétní levé inverze \(L_P\) má \(4L_P\) celé položky. Kódování

\[
g=4L_Px,\qquad x=Pg/4
\]

je tudíž celé pro každý celočíselný stav z \(\mathcal V\), a současně je vratné na svém obrazu. Po dvou skutečných ticích H3 odečteme přesně \(Tx\).

Původní stav s energií \(12\) se v tomto kódování zobrazí na

\[
g=(2,\ 2+4j+4j^3,\ 0),
\]

s úplným účtem

\[
(M,R_{\rm rad},H,Q)=(0,0,64+32j^2+32j^3,96).
\]

Toto první kódování přenáší dynamiku, ale nemá pro všechny vstupy jeden společný poměr mezi \(Q\) a \(E\). Samo o sobě to není překážka jiného kódování, jak ukazuje následující konstrukce.

Na témže toru lze doplnit i čtyři statické rozměry celého šestnáctirozměrného algebraického prostoru: do zbývající dvojice CLK vložíme \((s,s)\), která zůstává beze změny. K \(P\) připojíme čtyři nezávislé sloupce \((0,D_3[:,0:4])\). Výsledná čtvercová matice je invertibilní a její inverze má společný jmenovatel \(20\); jednotné vynásobení tímto číslem dává celočíselné kódování. Stavy mimo vazby tím nezískávají fyzikální výklad.

### Přesný most zachovávající i celkovou energii

Použijme nejmenší proudící stav \(w\) z oddílu 8 a jeho časově obrácený stav \(\widehat w=(e,-b)\). Definujme

\[
W=[T^{-k}w]_{k=0}^3,\qquad
\widehat W=[T^{-k}\widehat w]_{k=0}^3,\qquad
V=[T^{-k}a_3]_{k=0}^3.
\]

Tyto tři cyklické prostory jsou navzájem ortogonální. Jejich Gramovy matice jsou

\[
W^TW=\widehat W^T\widehat W=10I-2\mathbf1\mathbf1^T,\qquad
V^TV=\frac18(10I-2\mathbf1\mathbf1^T).
\]

Nyní položme

\[
B=\left[\frac{W+\widehat W}{2},\
\frac{W-\widehat W}{2},\
2V\right],\qquad
L=(B^TB)^{-1}B^T.
\]

Přesně platí

\[
B^TB=\operatorname{diag}(G_0,G_0,G_0),\quad
G_0=5I_4-\mathbf1\mathbf1^T,\qquad
TB=B\,\operatorname{diag}(M_{j^4},M_{j^4},M_{j^4}).
\]

Proto

\[
E(Bg)=\sum_iq(g_i).
\]

Matice \(B\) má jmenovatel \(2\), \(L\) jmenovatel \(10\). Na celé invariantní mříži \(\Lambda_{\mathcal V}\) však už \(5Lx\) má celé koeficienty. To je ověřeno na celé mřížové bázi a také samostatným celočíselným maticovým certifikátem v kódu.

Pro jednotné celočíselné kódování všech těchto stavů volíme

\[
\boxed{g=5Lx,\qquad x=Bg/5,\qquad Q_{\rm H3}=50E(x).}
\]

Přepočet \(Q_{\rm H3}/50=E\) je pevný pro celý tento nosič. Všechny součásti účtu jsou zahrnuty. Pro původní stav je

\[
g_1=-4-4j+5j^2-7j^3,\quad
g_2=2+4j+j^2+3j^3,\quad
g_3=-2-2j-6j^3,
\]

a \(Q_{\rm H3}=600\).

Toto je přesná matematická shoda celkových kvadratických forem za dodaného kódování. Nenahrazuje fyzikální výběr energie ani nativní přípravný a čtecí mechanismus.

### Co dělá jediný skutečný tik

Jestliže \(\iota_p(x)\) označuje úplné kódované pole včetně bitu, platí

\[
F_{\rm H3}\iota_p(x)=\iota_{1-p}(T^3x),\qquad
F_{\rm H3}^2\iota_0(x)=\iota_0(Tx).
\]

Důvodem je \(\rho=(j^4)^3\). Dvojice tiků je skutečný návrat párovacího bitu. Jednotlivý tik v tomto odečtu znamená \(T^3\), nikoli \(T_1\). Přesné vložení proto neodvozuje původní jednotkový Maxwellův krok jako jemnější časový průběh.

## 11. Rozhodující protipříklad: shoda dynamiky a energie nepřenáší místní tok

Na protilehlé dvojici je

\[
q(g)=q(\rho g),\qquad g\bar g=(\rho g)\overline{\rho g}.
\]

Každé jednotlivé slovo si tedy zachová svůj hermitovský i skalární účet. **Nativní místní energetický tok je na každém kontaktu nulový**, přestože se jeho slova mění a celé pole obíhá.

Ještě ostřejší je nejmenší příklad. Na čtyřrozměrném prostoru generovaném \(w\) lze vložit jen jednu dvojici \((g,-g)\), se stejnou vratnou vazbou přes \(W\). Její energie splňuje přímo

\[
E(Wg)=2q(g)=Q_{\rm H3}.
\]

Počátek \(g=1\) má \(E=Q_{\rm H3}=4\). Nativní H3 tok je všude nula, zatímco incidenční tok \(\mathcal F(w)\) je výslovně nenulová matice z oddílu 8.

Tím je přesně vyvrácena inference

\[
\text{stejná vratná dynamika a stejná celková energie}
\ \Longrightarrow\
\text{stejný místní energetický tok}.
\]

Vyvrácena je tato inference a tento druh vložení toku. Není tím dokázána nemožnost jiného místního H3 aparátu.

### Proudící nativní kontrola z #2358

Čtyřmístný profil

\[
\mathrm{CORR}=(2r,0,-2r,0)
\]

se pod dvěma skutečnými tiky mění na profil s \(r\mapsto\rho r\). Tři nezávislé takové řádky na H3 \(4\times4\) opět poskytují dvanáctirozměrný nosič racionálně konjugovaný k \(T\), tentokrát se skutečnou nativní cirkulací.

Tato větší konstrukce zahrnuje \(64\) slov a párovací bit; obecně má šest nenulových slov v sudém řezu a dvanáct v mezilehlém řezu. Při jednotkových fázových amplitudách je úplný skalární účet \(48\) a za deset tiků projde každou aktivní orientovanou vazbou \(25\) jednotek nativního účtu.

Ani nenulový nativní tok sám nestačí. Přesná kontrola v kódu dává dvě přípravy se stejnými úplnými nativními účty a stejnými nativními integrovanými proudy, ale rozdílnými Maxwellovými incidenčními toky: jeden je nulový, druhý nenulový. Relativní fáze mezi kódovanými složkami se v incidenčním čtení projeví, ač součet toků oddělených nativních řádků zůstane stejný.

## 12. Co přinášejí #2358 a #2360

| Zdroj | Co skutečně poskytuje pro tuto práci | Co zůstává oddělené |
|---|---|---|
| #2358 | Skutečný proudící pětifázový profil, úplné účty a návraty celého doplňku | Jeho dvě operace jsou mocniny jednoho \(F\), tedy komutují; samy nedávají potřebnou prostorovou identifikaci toku |
| #2360 | Dva skutečné předem uložené příkazy, započtený výběr fáze a přesnou dvoutikovou návratnost bitu | Výběr je v dané konstrukci zachován řádkovými součty; není automaticky přepisovatelným řadičem ani přípravou našeho globálního kódu |
| Tento rozbor | Přesný přenos \(T_2\) do \(F_{\rm H3}^2\), celočíselné kódování a metrickou variantu | Místní energetický tok, příprava, místní odečet, topologický a fyzikální výklad |

Vzniká tedy konkrétní spojení, které je silnější než shoda periody nebo tabulka pěti stavů: na společném dvanáctirozměrném nosiči je dokázána lineární identita přechodů a přesný zpětný odečet. Kódování bylo sestrojeno podle již známého cílového \(T_2\). Proto je to realizace dodaného působení, nikoli odvození, že H3 samo vybírá právě tento Maxwellův model a jeho časový parametr.

## 13. Nejmenší aparát: konečný verdikt po jednotlivých třídách

| Přesně vymezená úloha | Výsledek |
|---|---|
| Nejmenší modelová energie nenulového celočíselného oběhu s vazbami | \(4\), dosaženo i s nenulovým tokem |
| Nejméně původních souřadnic aktivních během oběhu s nenulovým tokem | \(15\), dokázáno při libovolné energii |
| Nejmenší konečný automat pro jeden nenulový oběh | 5 stavů |
| Nejmenší racionální lineární nosič jednoho oběhu | 4 souřadnice |
| Celý dynamický racionální nosič | 12 souřadnic |
| Nejmenší torus přípustný daným H3 zákonem | \(2\times2\), 16 slov a párovací bit |
| Realizace jednoho cyklického podprostoru v popsané H3 třídě | 1 protilehlá dvojice, ostatní slova nulová |
| Realizace celého dynamického sektoru v této třídě | 3 protilehlé dvojice |
| Nativní realizace požadovaného nenulového incidenčního toku se shodou místních bilancí | Otevřená |
| Globálně nejmenší úplný fyzický přístroj včetně přípravy a odečtu | Neurčen; bez realizace toku jej tato práce nevymezuje |

Počet tří dvojic je minimální pro tuto lineární třídu, protože jedno nezávislé slovo z \(\mathbb Z[j]\) nese čtyři racionální stupně volnosti. Nejde o důkaz minima mezi všemi nelineárními kódy nebo všemi možnými H3 architekturami.

## 14. Další přesný cíl a falzifikátory

Další práce má hledat **místní, započtené vložení**, nikoli další shodu řádu pět. Její smlouva má obsahovat současně:

1. pevnou přípravu a kódování úplných stavů, včetně bitu, skladů a všech nulových součástí;
2. skutečný přechod pod nezměněným H3 a přesný návrat společného připraveného doplňku;
3. předem dané přiřazení původních šestnácti energetických účtů k místním nativním účtům;
4. pevný přepočet toků na vazbách, který zachová místní bilance a všechny křížové fázové členy;
5. důkaz platnosti pro celý stanovený vstupní nosič, nikoli jen pro jeden vybraný oběh.

Konkrétní zkouška může mít podobu rovnosti

\[
E_i^{\rm model}(x)=\sum_a L_{ia}\,\varepsilon_a^{\rm H3}(\iota(x)),\qquad
j_{ij}^{\rm model}(x)=
\sum_{\tau=0}^{1}\sum_{a\to b}
K_{ij,a\to b}\,
j_{a\to b}^{\rm H3}\!\left(F_{\rm H3}^{\tau}\iota(x)\right),
\]

s pevnými, předem zdůvodněnými místními mapami \(L,K\). Jejich význam a přípustná třída se musí určit nezávisle na tom, zda reprodukují požadovaný tok. Tato rovnice je návrh následující ověřitelné úlohy, ne nový fyzikální zákon.

Popsaný torus \(2\times2\) tento test toku okamžitě nesplní: pravá strana tokové rovnice je identicky nulová a levá není. Větší konstrukce s oddělenými proudícími řádky selže na přípravách se stejnými nativními proudy a různou relativní fází.

Takové selhání nevylučuje propojené řádky, aktivní B kontakty nebo jiné započtené zařízení. Přesně ale ukazuje, že příští aparát musí zachytit vzájemné fáze v místním přenosu, nikoli je ponechat pouze v globálním odečtu.

## 15. Ověření a způsob opakování

Balíček obsahuje tři samostatně napsané ověřovače a zvláštní oponentskou kontrolu metrického mostu. Používají pouze standardní knihovnu Pythonu, celá čísla a přesné zlomky. Původní projektové ověřovače se neimportují. Metrická oponentura používá vlastní maticovou aritmetiku autora prvního ověřovače, nikoli implementaci nativního pomocníka.

| Program | Co kontroluje |
|---|---|
| verify_periodic_flows.py | Charakteristický mnohočlen, \(T^5\), vazby a místní bilance, všech 136 kvadratických koeficientů toku, dimenzi a prostotu tokové mapy, úplné mřížové indexy a původní příklad |
| verify_minimum.py | Úplný výčet všech stavů do normy 8, minimum \(E=4\), počty oběhů a toků, šest nejmenších směrů, rozklad původního toku a všech 120 dvojic trvale nulových souřadnic |
| verify_native_bridge.py | Doslovný zákon H3, celá kódování a jejich inverze, všechny nativní účty, úplné návraty, matice propojení, metrický most a protipříklady přenosu místního toku |
| verify_metric_countercheck.py | Zvlášť odvozenou celou mřížovou bázi kódování, jmenovatele, metriku a vztah jednoho i dvou tiků |

Po rozbalení lze spustit:

    python3 verify_all.py

Jednotlivě:

    python3 verify_periodic_flows.py
    python3 verify_minimum.py
    python3 verify_native_bridge.py
    python3 verify_metric_countercheck.py

Soubor VERIFICATION.md zaznamenává skutečné příkazy, prostředí, návratové kódy, nulový stderr a otisky přesných výstupů. Soubor SHA256SUMS váže obsah balíčku.

### Co je přečtené, přepočtené a otevřené

**Přečteno:** přesně určené revize tří PR, aktuální autoritativní základ a relevantní důkazy i zdrojový zákon H3.

**Nově přepočteno:** původní pětice stavů a celý tok; spektrum a pátá mocnina; všechny koeficienty obecné tokové identity; obě celočíselné mříže; energetická a prostorová minima; vlastní nové nativní konstrukce a jejich místní i celkové účty.

**Matematicky odvozeno:** úplná klasifikace period, podmínka nulového toku, dosažitelnost celého šestirozměrného racionálního a reálného prostoru toků, jedinečnost kladného racionálního kroku v dané rodině a přesné vztahy mezi novými H3 konstrukcemi a \(T_2\).

**Otevřeno:** nativní místní přenos požadovaného incidenčního toku, autonomní příprava a čtení, výběr geometrie a hmotových forem, spojení s úplným nativním \(U\) a fyzikální realizace elektromagnetismu.

Samostatné implementace i oponentura vznikly v jedné relaci. Nejsou vydávány za vnější vědecké přijetí ani za splnění formální dvouarchitekturní brány. Závěry zůstávají NON-CANONICAL.
