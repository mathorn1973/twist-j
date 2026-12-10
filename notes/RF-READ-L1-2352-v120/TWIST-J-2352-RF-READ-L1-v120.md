# Harmonický odečet a vratný záznam směru proudu

**TWIST-J #2352 · NON-CANONICAL · podklad pro v120**  
**Datum:** 10. prosince 2026  
**Zkoumaná revize:** `1317209e2fa3a8165513d9910f866e9348dc09e6`  
**Stav:** candidate-T pro podané důkazy; candidate-C pro přesné konečné kontroly; dodaný rozvrh kontaktů je součástí zvoleného modelu. **Autonomní RF-READ-L1 zůstává otevřené.**

## 1. Výsledek

Harmonický princip platí pro všech třicet původních příprav. Navíc lze použít jediný společný koeficient, který bere materiál přímo z jeho skutečné hodnoty:

\[
\boxed{A(d)=J\bigl(d\overline d-2\bigr)-\rho^3,\qquad
\operatorname{sgn}W_Q(d,k,p)=
\operatorname{sgn}\!\left((2p-1)\operatorname{Tr}[A(d)\rho^k]\right).}
\]

Platí pro \(d\in\{1,J^2,J^{-2}\}\), \(k\in\mathbb Z_5\) a \(p\in\{0,1\}\). Žádný z těchto odečtů není nulový.

Byl také sestrojen **jeden pevný vratný kontaktní program pro všechny tři materiály a oba bity**. Zapisuje směr do skutečného páru slov, funguje na všech pěti obsazeních výstupní paměti, zachovává oba lineární sektorové účty, úplné \(H\) a \(Q\), a po dokončení vrací zdroj i pracovní paměť. Má 39 algebraických slov, přidaný účet 53 a používá 168 původních kroků H3 a 16 850 vložených kontaktů C.

**Tento výsledek má přesnou konstrukční mez:** kontakty jsou uskutečněné v širším modelu konečných slov přijatého kontaktu C; jejich pořadí a přístup k portům jsou dodané. Není sestrojen větší torus, na němž by tentýž program samočinně vykonával nezměněný H3 krok. Účet 53 zahrnuje všechna přidaná datová slova, nikoli dosud nesestrojený fyzický řadič. Není tedy účtem hotového autonomního přístroje.

Dvě podané překážky vymezují, kudy přístroj nelze připojit:

1. Libovolně dlouhé historie všech místních norem a účtů na původním nosiči nerozliší oba směry.
2. Na všech původních lichých sloupcích je místní kontakt B trvale zakázán invariantem modulo \(1-j\). Přidání další zásoby při zachování původních počátečních slov tento zákaz neodstraní.

Obě jsou skutečné věty o výslovně vymezených třídách. Ani jedna není obecným zákazem všech přístrojů RF-READ-L1.

## 2. Zdroje, autorita a rozsah

Základ tvoří [PR #2352][pr], jeho [úplná příprava a výsledky][readme], [přesný zákon][prereg], [odvození bloků][proof], [původní aritmetika][core] a [původní průchody][reference], vše na uvedené revizi. Živý odkaz na PR byl při načtení stále konceptem na témže commitu.

Při práci byl ověřen veřejný `main` na `aec3b579fe6ec3c77d44a555bc2f773017ded43f`. Aktivní autoritou zůstával **Public Canon v119**, obsah `d54944337246a2360d710a6fb238ef98bc3e89c5`, nikoli připravované v120. Ověřený soubor Kánonu měl 1 668 531 bajtů a SHA-256 `3e88ebe52bafbcb521285dbe8ce907ee3324975c1563791575d7aa5d89b77b3d`. Značka `canon-v119` ukazovala přes objekt `3e5f4554fc4059da3a1fc51718c953736b5ad243` na `25a055708bdc3342d6ccd387dbb29b7a02bdfdea`; obsah i značka jsou předky ověřeného main. Požadované architekturní kontroly a souhrnná kontrola main byly úspěšné. To ověřuje výchozí autoritu, nikoli přijetí zdejších nových výsledků.

Převzaté jsou zákony C/B, třicet příprav a definice orientovaného proudu. Nové jsou společný harmonický koeficient, konkrétní zapisovací program, jeho účet a níže uvedená přesná překážka rozhraní. Čistá fázová brána navazuje také na nekanonický kontaktní zápis Harmoniky; je zde úplně odvozena z přijatého C a znovu ověřena. Nepředpokládá přijetí jiného nekanonického výsledku do Kánonu.

RF-READ-L1 je ve zdrojovém README pojmenovaná výzkumná povinnost: nativní čtení fáze či proudu s pamětí, zásobou a zpětným působením. Není tam zmrazena úplná třída všech přípustných detektorů. Omezující věta proto nesmí být vydávána za rozhodnutí této celé otevřené povinnosti.

## 3. Přesná konvence

Pracujeme v

\[
\mathcal O=\mathbb Z[j],\quad 1+j+j^2+j^3+j^4=0,
\quad \rho=j^2,\quad j=\rho^3,
\quad J=1+\rho,\quad I=J^{-1}=-j-j^2.
\]

Dále \(h(x)=x\overline x\), \(q(x)=\operatorname{Tr}(h(x))/2\),
\(\varphi=-\rho-\rho^4\), \(\Theta=h(J)=2-\varphi\) a \(\Delta=1-\rho\).
Symbol \(I\) zde označuje inverzi J, nikoli imaginární jednotku.

Původní zdroj má osm buněk na toru \(4\times2\), čtyři slova v každé buňce a párovací bit. Materiál je všude \((d,-d)\). V obou řádcích je CLK \((-2,0,2,0)\); CORR je v řádku nula \((2\rho^k,0,-2\rho^k,0)\), ve druhém řádku nula.

Jeden původní krok \(F\) provede prostorové C, místní B a změnu bitu. Kontakt C přijme dvojici právě při \(u-v\in2\mathcal O\). Potom

\[
C(u,v)=\left(\frac{u+v}{2}+\rho\frac{u-v}{2},
              \frac{u+v}{2}-\rho\frac{u-v}{2}\right).
\]

Při odmítnutí je identitou. Půlení se používá pouze na dělitelných koeficientech. Platí \(C^5=1\) a \(C^{-1}=C^4\). Kontakt B zachová oba místní středy a při splněné paritě zamění mezery podle původních rezonančních podmínek:

\[
h(f)=\Theta h(d)\Rightarrow(d,f)\mapsto(Jd,If),\qquad
h(d)=\Theta h(f)\Rightarrow(d,f)\mapsto(Id,Jf),
\]

s původními podmínkami nenulovosti a pořadím větví. Je to involuce.

\(W_Q\) je celoperiodický přenos přes **každou kladně orientovanou vodorovnou hranu původního zdroje**. Není označením fyzikálně kalibrovaného proudu. V kontaktním přístroji níže se počítá proud původních F podkroků; vložené čtecí kontakty mají vlastní přenosy a nejsou vydávány za nepozorovatelnou nulovou dobu původního H3.

## 4. Všech šest proudových tabulek

| Materiál | Počáteční p | Nejmenší perioda T | Q zdroje | k=0 | k=1 | k=2 | k=3 | k=4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| \(1\) | 0 | 14 | 80 | 5 | −5 | 5 | −5 | 5 |
| \(1\) | 1 | 14 | 80 | −5 | 5 | −5 | 5 | −5 |
| \(J^2\) | 0 | 12 | 160 | −5 | 5 | 5 | 5 | −5 |
| \(J^2\) | 1 | 12 | 160 | 5 | −5 | −5 | −5 | 5 |
| \(J^{-2}\) | 0 | 12 | 160 | 15 | 15 | −15 | 15 | 15 |
| \(J^{-2}\) | 1 | 12 | 160 | −15 | −15 | 15 | −15 | −15 |

Střední proud je přesně \(W_Q/T\). Každý svislý proud je nulový při každém skutečném kroku. Hermitovský přenos je \(W_H=(W_Q/5)(2+\varphi)\). Úplné lineární součty zdroje jsou nulové. Jeho H je postupně \(40\), \(104-48\varphi\) a \(56+48\varphi\); dvě rodiny s Q=160 tedy nemají shodné H.

### Proč tabulka platí

Dva transportní kroky z připraveného řezu posunou fázi \(k\to k+1\). Mezi nimi je řádek

\[
\rho^k(J,(-1)^p\Delta,-J,-(-1)^p\Delta).
\]

V tomto řezu B odmítá na paritě. Ve druhém řezu je na obou vrcholech \(f=\pm(1+\rho^e)\), \(e=k+1\). Normy těchto mezer jsou postupně \(4,\Theta,\Theta^{-1},\Theta^{-1},\Theta\). Z původních B podmínek tedy plyne:

| Materiál | e=0 | e=1 | e=2 | e=3 | e=4 |
|---|---:|---:|---:|---:|---:|
| \(1\) | 0 | B1 | B2 | B2 | B1 |
| \(J^2\) | 0 | B2 | 0 | 0 | B2 |
| \(J^{-2}\) | 0 | 0 | B1 | B1 | 0 |

Aktivní B změní paritu nesoucích slov. Následující C odmítne příslušné dvojice a zpětná větev B obnoví připravený stav. Tím vznikne jeden čekací tik. Každý blok proto trvá dvě nebo tři doby a přenese \(5(-1)^p\). Označíme-li aktivitu fáze \(a_d(e)\), připravený přechod je

\[
(k,p)\longmapsto(k+1,p\mathbin{\mathrm{XOR}}a_d(k+1)).
\]

Za pět bloků je aktivit 4, 2 nebo 2. Fáze i bit se vrátí za 14, 12 nebo 12 tiků. Dřívější úplný návrat vylučují smíšený tvar a změněný materiál po aktivním B; mezi připravenými řezy se pátá kořenová fáze poprvé opakuje po pěti blocích. Součet pěti blokových znamének dává celou tabulku.

## 5. Harmonické zobecnění

Pro celočíselný koeficient \(\alpha=\sum_{r=0}^4c_r\rho^r\) platí

\[
\operatorname{Tr}(\alpha\rho^k)=5c_{-k\bmod5}-\sum_{r=0}^4c_r.
\]

Je to přímý důsledek \(\operatorname{Tr}(1)=4\) a \(\operatorname{Tr}(\rho^r)=-1\) pro nenulové r. Při známém materiálu stačí tři krátké koeficienty:

| Materiál | Koeficient \(\alpha_d\) | \(R_d(k)=\operatorname{Tr}(\alpha_d\rho^k)\), k=0…4 |
|---|---|---|
| \(1\) | \(\rho^2+\rho^4\) | \((-2,3,-2,3,-2)\) |
| \(J^2\) | \(1+\rho\) | \((3,-2,-2,-2,3)\) |
| \(J^{-2}\) | \(\rho^3\) | \((-1,-1,4,-1,-1)\) |

Ve všech řádcích platí \(\operatorname{sgn}W_Q=-(−1)^p\operatorname{sgn}R_d(k)\). Dokonce

\[
W_Q=(−1)^p\begin{cases}
1-2R_d(k),&d=1,J^2,\\
9-6R_d(k),&d=J^{-2}.
\end{cases}
\]

V třídě jediného takového stopového odečtu jsou potřebné a dostačující počty kořenových členů 2, 2 a 1. Jeden člen dává dělení 1:4, a nemůže proto dát dělení 2:3. Toto je pouze minimum algebraického koeficientu v uvedené třídě; není to minimum zásoby ani velikosti přístroje.

### Jeden koeficient ze skutečného materiálu

Identita \(J\varphi=\rho^3\) dává

\[
A(1)=\rho^2+\rho^4,\quad A(J^2)=3J-4\rho^3,
\quad A(J^{-2})=2\rho^3.
\]

Protože \(h(J^2)=5-3\varphi\) a \(h(J^{-2})=2+3\varphi\), všechny tři hodnoty jsou právě \(A(d)=J(h(d)-2)-\rho^3\). Jejich stopové řady jsou

| Materiál | k=0 | k=1 | k=2 | k=3 | k=4 |
|---|---:|---:|---:|---:|---:|
| \(1\) | −2 | 3 | −2 | 3 | −2 |
| \(J^2\) | 13 | −2 | −22 | −2 | 13 |
| \(J^{-2}\) | −2 | −2 | 8 | −2 | −2 |

Znaménka souhlasí s krátkými řadami. Tím je dokázán hlavní vzorec bez dosazování názvu materiálové rodiny. Mimo uvedené tři přípravy se žádná jeho správnost netvrdí. Algebraické násobení, stopa a znaménko v tomto vzorci nejsou automaticky přístrojovými operacemi.

## 6. Skutečné kontaktní brány paměti

Paměťová fáze se nese opačným párem

\[
M_m=(2j^m,-2j^m),\qquad m\in\mathbb Z_5.
\]

Obě slova jsou fyzicky zahrnuta do modelového inventáře. Každý pár má nulový součet, H=8 a Q=16. Zdrojová fáze k je exponentem \(\rho\), paměťová fáze m exponentem j.

### Nula jako skutečná podmínka kontaktu

Nechť řídicí slovo z je buď přesná nula, nebo liché, tj. neleží v \(2\mathcal O\). Pro \(T=C_{z,M_+}\) a \(B_M=C_{M_+,M_-}\) použijeme pevný časový seznam

\[
H_r:\quad T,\ B_M^r,\ T^4,\ B_M^{5-r},\qquad r=1,2,3,4.
\]

Má deset dopředných kontaktů. Pro liché z se obě části T odmítnou a otočení paměti se zruší. Pro z=0 první T vytvoří \((\Delta j^m,Jj^m)\); obě slova jsou lichá. Prostřední \(B_M^r\) pak odmítá, \(T^4\) obnoví řídicí nulu a poslední otočení posune paměť o \(-2r\) modulo pět. Volba \(r=2\delta\pmod5\) tedy realizuje

\[
m\mapsto m+\delta[z=0].
\]

Znak podmínky popisuje prokázaný účinek. Prováděný seznam obsahuje pouze kontakty C, žádný samostatný test rovnosti s nulou.

### Výběr jedné paměťové fáze

Použijeme \(R=2\) a pomocné slovo \(P=j-j^4\), \(q(P)=5\). Dva kontakty mezi R a \(2j^a\) vytvoří v prvním portu

\[
X_a=(1+j^4)+(1-j^4)j^a.
\]

Jeho pět zbytků modulo dva je různých. Jen při a=1 přijme kontakt s P a platí \(C(j+j^4,j-j^4)=(2j,0)\). Tříkontaktní slovo W tak vytvoří přesnou nulu právě na zvolené fázi. Jinde nechá P původní a liché. Inverze W má sedm kontaktů.

Předotočením zdrojového opačného páru o \(\rho^s\), \(s=3(1-b)\pmod5\), následným W, branou H a odvoláním příprav dostaneme

\[
K_{b,\delta}:(a,m)\mapsto(a,m+\delta[a=b]).
\]

Veškerá ostatní slova se vrátí. Pro b=1 stačí 20 kontaktů, jinak 25. Použité b a δ jsou pevnými součástmi seznamu, ne čtenými vstupy. Referenci R si program půjčuje z původního \(\mathrm{CLK}(2,1)=2\), který je na celé původní orbitě stálý. Každá brána jej vrací před dalším krokem F; není počítán podruhé.

## 7. Společný snímač proudu

Přidáme P a tři opačné paměťové páry S, A, Z. S je pracovní značka, A sčítá příspěvky a Z uchovává výsledek. S a A začínají fází nula, Z smí začít libovolnou fází m.

Po každém úplném F položme

\[
X=\mathrm{CORR}(0,0),\qquad Y=\mathrm{CORR}(1,0).
\]

Pevné slovo G nejprve nulově řízenou branou přičte do S jednu při Y=0, potom provede C(X,Y), přičte do S dvě při novém Y=0 a odvolá zkušební kontakt pomocí C⁴. Má 25 kontaktů. V prvním smíšeném řezu dostáváme přesně

\[
C(J\rho^k,\Delta\rho^k)_2=(1-\rho^2)\rho^k,\qquad
C(J\rho^k,-\Delta\rho^k)_2=0.
\]

První hodnota je lichá. U připraveného řezu dává C(2ρᵏ,0) lichý druhý port. Po aktivním B je X liché a C(X,0) odmítne. Proto G skutečně vytváří následující čtyři značky:

| Řez původního děje | Fáze S | Příspěvek do A |
|---|---:|---:|
| Smíšený řez bloku s p=0 | 0 | +1 |
| Smíšený řez bloku s p=1 | 2 | −1 |
| Připravený řez | 1 | 0 |
| Řez po aktivním B | 3 | 0 |

Brány \(K_{0,1}\) a \(K_{2,4}\) zapíší příspěvek do A; následuje odvolání G. Celý snímač má **100 kontaktů**. Zdroj, R, P a S jsou na jeho konci přesně původní. Každý transportní blok se započte jednou, v prvním smíšeném řezu, se znaménkem skutečného bitu tohoto bloku.

### Proč stačí jeden program bez volby materiálu

První část provede 84 opakování „F, snímač“. Číslo 84 je společným násobkem úplných period. Zdroj se vrátí. Součet podepsaných bloků a jeho zbytky jsou:

| Materiál | Počet oběhů | Kladný směr | Zbytek mod 5 | Záporný směr | Zbytek mod 5 |
|---|---:|---:|---:|---:|---:|
| \(1\) | 6 | 6 | 1 | −6 | 4 |
| \(J^2\) | 7 | 7 | 2 | −7 | 3 |
| \(J^{-2}\) | 7 | 21 | 1 | −21 | 4 |

Kladné součty jsou tedy v paměťových fázích 1 nebo 2, záporné 3 nebo 4. Dvě brány \(K_{3,1}\), \(K_{4,1}\) přičtou do Z jednu právě na záporné větvi. Poté dalších 84 opakování F se snímačem opačných příspěvků vyčistí A. Zdroj znovu projde celým počtem oběhů.

Úplný účinek je

\[
\boxed{(S_{d,k},p,P,S_0,A_0,Z_m)
\longmapsto(S_{d,k},p,P,S_0,A_0,Z_{m+[W_Q<0]}).}
\]

Seznam je doslova stejný pro všech \(3\cdot5\cdot2\cdot5=150\) vstupů. Má 168 F kroků a \(168\cdot100+50=16\,850\) vložených C. Při rozpisu původních F obsahuje ještě 2 688 původních prostorových C a 1 344 místních pokusů B. Počty kontaktů nejsou přejmenovány na počet tiků jednoho rozšířeného autonomního H3.

V konstrukci se nikde jako instrukce nevyhodnocuje stopa, q, materiálová značka ani již známé znaménko proudu. Tyto funkce používá pouze ověřovač ke kontrole skutečně provedeného programu.

## 8. Účet a zpětné působení

Sedm přidaných slov má

\[
L_{\mathrm{navic}}=P=j-j^4,\qquad
H_{\mathrm{navic}}=26+\varphi,\qquad Q_{\mathrm{navic}}=5+3\cdot16=53.
\]

| Materiál | Slov v kontaktním modelu | Celé H | Celé Q |
|---|---:|---|---:|
| \(1\) | 39 | \(66+\varphi\) | 133 |
| \(J^2\) | 39 | \(130-47\varphi\) | 213 |
| \(J^{-2}\) | 39 | \(82+49\varphi\) | 213 |

Původní párovací bit je dále uchován. Všechna přidaná slova patří do radiačního sektoru. Vložené kontakty nepřevádějí lineární součet mezi materiálovým a radiačním sektorem. V každém primitivu platí \(L_m=0\), \(L_r=P\) a zachování uvedených H,Q.

Čtení zdroj skutečně ovlivňuje. Například kontakt řídicí nuly s paměťovým slovem 2jᵐ dočasně převede účet páru z \((0,8)\) na \((5,3)\). V úplných průchodech se Q původních 32 slov pohybuje mezi 75 a 85 pro první materiál, mezi 155 a 165 pro zbylé dva. Na hranici každého 100kontaktního snímání je však původní zdroj doslova obnoven. Zbytek soustavy nese přesnou protihodnotu; nevzniká bezplatné kopírování ani nezapočtená zásoba.

Zápis \(m\mapsto m+[W_Q<0]\pmod5\) je permutací všech obsazení. Starý obsah se nemaže. Pět opakování celého zařízení je na připraveném nosiči identitou; pro kladný proud je již jedno opakování identitou. To nedává neomezené uchování nezávislé historie v konečné paměti.

Z původně prázdného Z lze přidat vratný puls \(C(R,Z_+)^5\). Po druhém kontaktu má skutečná reference q=8 pro kladný proud a q=3 pro záporný; po pátém se celý pár vrátí. To dodává další nativně kontaktovatelný rozdíl stavu. Samostatný fyzikální přístroj na zobrazování čísla q tím není odvozen.

## 9. Dvě přesné překážky

### 9.1 Normové dějiny jsou slepé k orientaci

Při stejných d,k a opačných počátečních bitech se oba děje liší ve smíšeném řezu pouze znaménky CORR na lichých x. V připravených řezech a po aktivním B jsou všechna slova shodná. Délky bloků i větve B jsou stejné. Proto jsou po libovolně dlouhou dobu shodné:

- všechny jednotlivé hodnoty h a q;
- zbytky každého slotu modulo \(2\mathcal O\) i modulo \(1-j\);
- všechny místní značky B a jejich časování;
- dokonce celá slova ve vrcholových sloupcích x=0,2.

Proud je přesto opačný. Důkaz používá uvedený přesný tvar bloků a jejich návrat; lze jej také vyjádřit reflexí \(x\mapsto-x\), \(p\mapsto1-p\).

**Žádný pasivní čteč jen těchto historií, bez přístupu k párovacímu bitu či orientovaným kontaktům, nemůže správně rozlišit oba směry.** Neomezená paměť minulosti tuto ztrátu informace neodstraní. Náš kontaktní program používá rozdílná přesná slova a aktivní vazbu, takže do zakázané třídy nepatří.

### 9.2 Liché místní B porty jsou uzamčené zbytkem

Položme \(\lambda=1-j\), \(\mathcal O/(\lambda)=\mathbb F_5\). V každé pevné buňce označme nepůlené mezery

\[
D=\mathrm{MAT}_0-\mathrm{MAT}_2,\qquad E=\mathrm{CLK}-\mathrm{CORR}.
\]

**Věta:** Dvojice příznaků \((D\equiv0\pmod\lambda,E\equiv0\pmod\lambda)\) je místním invariantem celého H3 při libovolných celočíselných počátečních slovech.

Přijaté C mění každý adresovaný slot o násobek \(\rho-1\), tedy o násobek λ. B násobí mezery jednotkami J a I, jejichž zbytky jsou 2 a 3. Ani jeden krok proto nulovost zbytků nemění. Nepůlené mezery dovolují tvrzení použít i na řezech s odmítnutou paritou.

Pokud je právě jeden z obou zbytků nulový, nemůže B nikdy přijmout. Na paritně přípustném řezu by jeho norma modulo λ vyžadovala

\[
\operatorname{res}(f)^2=4\operatorname{res}(d)^2
\quad\text{nebo}\quad
\operatorname{res}(d)^2=4\operatorname{res}(f)^2,
\]

což by ztotožnilo nulu s nenulovým prvkem tělesa.

Na každé původní buňce s lichým x je E=0 a D=2d, přičemž zbytky d pro tři rodiny jsou 1,4,4. **B zde zůstane navždy nečinné.** Zákaz platí i po rozšíření toru a přidání libovolné zásoby, pokud zachováme původní počáteční sloty a používáme právě původní H3 zákon. Žádné množství dalších C kontaktů tuto konkrétní přípojku neotevře.

Tím je vyloučena přímá místní čtečka, která chce z původního lichého CORR vyvést signál přes jeho vlastní B do svislých MAT/CLK drah. Není vyloučen jiný přijímač s jinými počátečními zbytky, vazba přes sudé vrcholy ani jiné doložené rozhraní.

## 10. Přesná zbývající povinnost RF-READ-L1

V původním H3 se CORR přenáší pouze vodorovně, MAT a CLK svisle. Naše čtecí slovo obsahuje například kontakty CLK–CORR, které nejsou hranou tohoto prostorového pravidla. F navíc mezi čteními působí pouze na původních 32 slovech a pomocná slova čekají. Toto oddělení je součástí vnějšího rozvrhu, nikoli důsledkem H3.

Přidání řádků samo věc neřeší: mění původní svislé párování přes šev a neposkytuje přímé C propojení mezi dvěma CORR řádky. Vývoz informace přes původní liché B vylučuje předchozí věta. Sudé vrcholy jsou možnou cestou, jejich B však zároveň řídí čekání původního zdroje. Připojení musí znovu doložit celé společné trajektorie a zpětné působení.

Kladné uzavření by vyžadovalo jeden celý H3 nosič, úplnou společnou přípravu bez zapsání požadovaného výsledku, pevný počet původních tiků a přesnou rovnost obsahující zdroj, paměť, všechny pomocné buňky, řadič i párovací bit. Žádný vnější program by mezi tiky nevybíral další port. Muselo by být popsáno také uchování nebo předání záznamu a jeho další vratné použití.

**Takový autonomní svědek zde není dodán. Obecná neexistence také není dokázána.** K dispozici je úplně ověřená kontaktní mapa a přesný zákaz dvou konkrétních cest. Pracovní status RF-READ-L1 se proto nemění z otevřeného na uzavřený.

## 11. Kratší programy s předem zvoleným materiálem

Pokud je materiál součástí nastavení přístroje, stačí fázový záznam záporné množiny k, jeden skutečný kontaktový odečet bitu po prvním F a test jejich součtu modulo pět. Pomocné zápisy se odvolají, zdroj se vrátí zbývajícími dopřednými kroky periody. Ověřené ceny jsou:

| Zvolený materiál | Slov | Přidané Q | Celé Q | Vložené C | Původní F |
|---|---:|---:|---:|---:|---:|
| \(1\) | 37 | 37 | 117 | 135 | 14 |
| \(J^2\) | 37 | 37 | 197 | 145 | 12 |
| \(J^{-2}\) | 37 | 37 | 197 | 95 | 12 |

Jde o tři různé předem zvolené programy a jinou smlouvu než u společného snímače. V každém bylo ověřeno všech pět obsazení výstupu. Žádné globální minimum počtu slov, zásoby ani kontaktů nebylo dokázáno. Zásoba jejich fyzického řízení zůstává stejně otevřená.

## 12. Ověření a opakovatelnost

Samostatný soubor `overeni_2352.py` vyžaduje jen běžný Python 3 a jeho standardní knihovnu. Nepotřebuje síť, další soubory ani stažení repozitáře:

```bash
python3 overeni_2352.py > VYSLEDKY-nove.json
```

Používá pouze celá čísla; každému dělení předchází kontrola přesné dělitelnosti. Přípravy jsou přesné koeficienty, ne desetinné aproximace. Výstup obsahuje všech 30 původních průchodů a všech 150 paměťových případů společného programu.

Úplný balík obsahuje navíc odlišný pěti-souřadnicový ověřovač, vlastní ověřovač překážek, jejich výsledky, krátké varianty a podrobné důkazové přílohy. Druhý autor napsal svou aritmetiku, kontaktové brány i provedení samostatně podle matematického zadání. Po dokončení byly porovnány výstupy a doslovný rozvrh. Nejde o slepý pokus bez znalosti očekávaných matematických důsledků.

| Kontrola | Skutečně provedený rozsah |
|---|---|
| Původní nativní rodina | 30 příprav, 380 úplných tiků; celé C/B řezy, stráže, bit, účty, proudy, návrat |
| Srovnání s přesným zdrojem | Shoda všech 380 tiků s připnutým `core.py` |
| Společný kontaktní snímač | Dvě odlišné implementace všech 150 případů, jeden rozvrh |
| Doslovná inverze společného programu | 30 případů v prvním a všech 150 ve druhém ověřovači |
| Samostatné brány K | 500 kombinací výběru, vstupu, obsazené paměti a nenulového posunu ve druhém ověřovači |
| Kratší nastavitelné programy | Všech 150 případů, další opakování do úplného návratu |
| Normová slepota | 15 párů opačných bitů, 570 kontrol řezů |
| Obecná reflexní souměrnost | 128 konečných kontrol jako doplněk důkazu |
| Rozšířená pole a zbytkový zákaz | 60 běhů na 4×4 a 4×6, 1 920 tiků, 7 680 kontrol původních lichých B |

Konečné kontroly doplňují uvedené algebraické a indukční důkazy. Například 60 rozšířených běhů samo nedokazuje zákaz libovolné zásoby; ten plyne z invariantu pro všechny celé koeficienty.

Otisk jediného společného seznamu příkazů je `339e917c43a1179530378867dbacc8364c8eaa255ac611a7dcff009431104a71`. Souhrnný otisk přesných primitivních průchodů prvního programu je `91bfbd482be18a28bcd56e22aa1310dd4c2875de4a5c0589fd1f6fc484f8646e`. Otisky doručených souborů jsou v `SHA256SUMS`.

**Přečtené:** zdrojová revize a příslušné části živě ověřeného Kánonu. **Spuštěné:** přiložené celočíselné programy. **Přepočtené:** původní tok, harmonické vzorce, kontaktní zápis, účty, inverze a uvedené konečné panely. **Nesestrojené:** samočinné H3 provedení rozvrhu, úplný autonomní řadič a jeho účet, fyzikální kalibrace či obecný minimální přístroj.

Všechny nové běhy pocházejí z jedné výzkumné relace na jedné architektuře. Dva odlišní autoři a kódy jsou kontrolou uvnitř této relace, nikoli vnější oponenturou nebo splněnou veřejnou dvouarchitekturní branou. Výsledek není formálně předregistrovanou veřejnou sondou. Do Kánonu, registru ani cizí větve nic nepovyšuje.

[pr]: https://github.com/mathorn1973/twist-j/pull/2352
[readme]: https://github.com/mathorn1973/twist-j/blob/1317209e2fa3a8165513d9910f866e9348dc09e6/probes/P-H3-REFERENCE-CIRCULATION-2/README.md
[prereg]: https://github.com/mathorn1973/twist-j/blob/1317209e2fa3a8165513d9910f866e9348dc09e6/probes/P-H3-REFERENCE-CIRCULATION-2/PREREG.md
[proof]: https://github.com/mathorn1973/twist-j/blob/1317209e2fa3a8165513d9910f866e9348dc09e6/probes/P-H3-REFERENCE-CIRCULATION-2/PROOF-REFERENCE.md
[core]: https://github.com/mathorn1973/twist-j/blob/1317209e2fa3a8165513d9910f866e9348dc09e6/probes/P-H3-REFERENCE-CIRCULATION-2/core.py
[reference]: https://github.com/mathorn1973/twist-j/blob/1317209e2fa3a8165513d9910f866e9348dc09e6/probes/P-H3-REFERENCE-CIRCULATION-2/reference.py
