# Od harmonického odečtu k autonomnímu záznamu a jeho skutečnému čtení

**NON-CANONICAL · L1 · podklad pro v120.**

Zdrojová úloha: [TWIST-J #2352][s2352], revize
`1317209e2fa3a8165513d9910f866e9348dc09e6`.
Předchozí výsledek: revize `b93af33dd7dc2f204f8b0972ecbcd643fefae910`,
[harmonický odečet a vratný kontaktní program](../RF-READ-L1-2352-v120/README.md).

## 1. Co se podařilo a co ještě není uzavřené

Předchozí společný detektor potřeboval 168 původních tiků a 16 850 vložených
kontaktů. Pořadí kontaktů i přístup k portům dostával zvenčí. Zde je poprvé
v této větvi předložen celý připravený nosič, na kterém **všechno zapisování
provede jediný nezměněný H3 krok**. Vnější program mezi tiky nic nevybírá.

Nový nosič má osm buněk, 32 slov a původní bit. Po 312 ticích vrátí radiační
část, původní bit a materiál v sudých sloupcích. Ve dvou lichých sloupcích
zanechá skutečný vratný materiálový záznam. Znaménko skutečného připojeného
skalárního proudu rozlišuje pro všechny tři rodiny, pět fází a oba bity.
Zapisuje rovněž do libovolné dvojice obsazených pětifázových pamětí.

**Plná uzávěra RF-READ-L1 však tímto nevznikla.** Příprava nového nosiče
mění zbytky na původních portech, které tam z původního zdroje nativně
změnit nelze. Jeho záznam navíc leží ve společné materiálové fázi sloupce;
další radiační řízení tuto fázi bez místní materiálové reference nevidí.

Zkonstruovali jsme také jiný, skutečný nativní porovnávač s takovou referencí.
Převádí relativní materiálovou fázi do radiačního slova a sám se opakuje.
Obě konstrukce však zatím nejsou na společném nosiči. Toto rozlišení je
součástí výsledku, nikoli odloženou technickou drobností.

## 2. Konvence a celé účty

Pracujeme pouze v

\[
\mathcal O=\mathbb Z[j],\quad \Phi_5(j)=0,\quad
\rho=j^2,\quad J=1+\rho,\quad I=J^{-1}=-j-j^2.
\]

Píšeme \(h(a)=a\bar a\), \(q(a)=\operatorname{Tr}h(a)/2\),
\(\varphi=-j^2-j^3\), \(\Theta=h(J)=2-\varphi\).
Materiál je \(d\in\{1,J^2,I^2\}\).

Celý H3 stav obsahuje všechny čtyři koleje každé buňky i párovací bit.
Původní C nejprve provede svislé párování MAT0, MAT2, CLK a vodorovné
párování CORR. Při sudém rozdílu dvojice otočí její integrální půlrozdíl
o \(\rho\); jinak odmítne. Následuje původní resonanční B a změna bitu.
Žádná z těchto podmínek se nezměnila.

Kontrolují se oba lineární součty \(M,R\), celý Hermitovský účet \(H\)
a skalární účet \(Q\), nikoli pouze poslední číslo. Inverze je doslovně
B následované opačným C při předchozím bitu.

## 3. Úplná nová příprava autonomního zapisovače

Zvolme pevné slovo

\[
c=2J+(1-\rho)\rho^4=1+2j^2+j^3,
\qquad h(c)=4-\varphi,\quad q(c)=7.
\]

Na toru \(4\times2\) označme dva paměťové parametry \(m,n\in\mathbb Z_5\).
Celé materiálové dvojice jsou:

| Sloupec x | MAT0,MAT2 na y=0 | MAT0,MAT2 na y=1 |
|---:|---|---|
| 0 | \((d,-d)\) | \((d,-d)\) |
| 1 | \((\rho^m d,-\rho^m d)\) | \((-J\rho^m d,J\rho^m d)\) |
| 2 | \((d,-d)\) | \((d,-d)\) |
| 3 | \((\rho^n d,-\rho^n d)\) | \((-I\rho^n d,I\rho^n d)\) |

Na obou řádcích je CLK \((-2,c,2,-c)\). CORR na y=0 je
\((2\rho^k,0,-2\rho^k,0)\); na y=1 jsou čtyři nuly. Bit p je libovolný.
Tuto úplnou přípravu označme \(E(d,k,p,m,n)\).

Pevné c neobsahuje výsledek. Materiáloví partneři však závisejí na d.
Je to jeden přesný předpis pro všechny rodiny, nikoli jeden pomocný stav
nezávislý i na neznámém materiálu. V každém případě se počítá všechna jeho zásoba.

Celé účty jsou

\[
\boxed{M=R=0,\qquad H=40-4\varphi+18h(d),\qquad Q=76+18q(d).}
\]

| d | h(d) | Celé H | Celé Q |
|---|---|---|---:|
| 1 | 1 | \(58-4\varphi\) | 112 |
| \(J^2\) | \(5-3\varphi\) | \(130-58\varphi\) | 202 |
| \(I^2\) | \(2+3\varphi\) | \(76+50\varphi\) | 202 |

Proti staré přípravě jde o přidané Q=32 nebo 42: čtyři reference c stojí
28 a změna materiálových partnerů další 4 nebo 14. Tato cena je úplná pro
novou dodanou přípravu. Žádné minimum ceny detektoru se netvrdí.

## 4. Proč záznam vzniká z původních kontaktů

Na normálním řezu má nesoucí řádek tvar

\[
(u,v,-u,-v),\qquad u=\rho^a+\rho^b,\quad v=\rho^a-\rho^b.
\]

Pravé nativní párování při p=0 posune b o jednu, při p=1 posune a.
Na sudých vrcholech se uplatní stejná přesná resonanční tabulka jako
v #2352. Nová lichá reference připouští paritu právě pro dvě dvojice:

\[
(a,b)=(4,0):\ f=J,
\qquad (a,b)=(0,4):\ f=-\varphi.
\]

Jejich normy jsou \(\Theta\) a \(\Theta^{-1}\). Z nich vznikají dvě
určené větve B podle skutečné normy materiálu.

Ve sloupci 1 přímé B1 změní horní a na Ja. Následující původní svislý
kontakt se setká s partnerem −Ja, otočí protilehlou dvojici o \(\rho\)
a reciproční B vrátí horní amplitudu. Zůstane právě přírůstek m o jednu.
Sloupec 3 s partnerem −Ia stejným způsobem zaznamenává přímé B2.
Při opačné větvi příslušný kontakt odmítne. Vše vyplývá z parity a normy.

Aktivní B na následující tik zastaví vodorovný přenos změnou parity.
Reciproční B pak obnoví normální řez. Jeden normální přechod tedy trvá
jeden nebo dva skutečné tiky. Celý předpis je podrobně odvozen
v [konstrukčním důkazu](native/PREPARED-RECEIVER.md).

Zredukovaná mapa má 50 fázově-bitových stavů v každé rodině. Z počátečních
diagonál a=b=k vzniknou tyto cykly:

| Rodina a skalární směr | Nativních tiků do návratu radiace | Přírůstek pamětí | W_Q za tento oběh |
|---|---:|---|---:|
| 1, kladný | 26 | (2,0) | 5 |
| 1, záporný | 26 | (0,2) | −5 |
| \(J^2\), kladný | 12 | (0,0) | 5 |
| \(J^2\), záporný | 24 | (0,2) | −5 |
| \(I^2\), kladný | 12 | (0,0) | 15 |
| \(I^2\), záporný | 24 | (2,0) | −15 |

Číslo \(312=\operatorname{lcm}(26,24,12)\) je nejmenší společné celé
okno návratu této radiační části. Zahrnutí obou pamětí dává 3100 doslovných
dosažitelných stavů, deset cyklů délky 130, deset délky 120 a padesát délky 12.

**Doména je podstatná.** Celá redukovaná mapa má také desetitikové cykly
mimo vstupní diagonály. Proto 312 není společný návrat všech jejích stavů.
Například normální (a,b,p)=(0,2,0) přejde po 312 na (1,3,0).
Audit 3750 normálních stavů kontroluje místní návratový předpis;
750 úplných vstupů kontroluje vlastní větu o F^312. Tyto počty se nezaměňují.

## 5. Celá vratná mapa a harmonický záznam

Pro všech 750 vstupů platí

\[
\boxed{F^{312}E(d,k,p,m,n)=E(d,k,p,m+\delta_1,n+\delta_3).}
\]

| Rodina a směr | \((\delta_1,\delta_3)\) | W_Q za 312 tiků, každý kladný řez |
|---|---|---:|
| 1, kladný | (4,0) | 60 |
| 1, záporný | (0,4) | −60 |
| \(J^2\), kladný | (0,0) | 130 |
| \(J^2\), záporný | (0,1) | −65 |
| \(I^2\), kladný | (0,0) | 390 |
| \(I^2\), záporný | (1,0) | −195 |

Jde o skutečný proud připojeného nosiče, spočtený z každého jeho kontaktu.
Jeho znaménko se ve všech třiceti případech shoduje také s původním zdrojem.
Paměť je obsažena v osmi materiálových slovech; hostitelský program do ní
žádný přírůstek nevpisuje. Jen porovnává výstup skutečných 312 kroků s uvedenou rovností.

Pro prázdné počáteční fáze m=n=0 je nad vzniklým záznamem společné čtení

\[
\boxed{\operatorname{Tr}(J\rho^m)+\operatorname{Tr}(\rho^n)=
\begin{cases}7,&W_Q>0,\\2,&W_Q<0.\end{cases}}
\]

Ze skutečných materiálových slov A=\(\rho^m d\), B=\(\rho^n d\) jde o
\(\operatorname{Tr}[d^{-1}(JA+B)]\); d je jednotka, takže i tato algebra
zůstává celočíselná. **Je to zatím matematický odečet.** Fyzický převod
této stopy do dalšího slova téhož přístroje není tímto vzorcem sestrojen.

Na všech 25 obsazeních se provádí vratné přičítání. Rozlišení hodnotami
7 a 2 se na neznámém počátečním obsazení netvrdí. Po pěti takových oknech
se celý připravený nosič vrací; 1560 je společná úplná perioda rodiny.

### Zpětné působení mění i celý Hermitovský tok

| Rodina a směr | W_H za 312 tiků |
|---|---|
| 1, kladný / záporný | \(\pm(84-108\varphi)\) |
| \(J^2\), kladný | \(52+26\varphi\) |
| \(J^2\), záporný | \(39-143\varphi\) |
| \(I^2\), kladný | \(156+78\varphi\) |
| \(I^2\), záporný | \(-143+91\varphi\) |

Vždy \(\operatorname{Tr}W_H=2W_Q\), ale původní poměr
\(W_H=(W_Q/5)(2+\varphi)\) už neplatí. Některé hodnoty mají v obou reálných
vnořeních opačná znaménka. Zapisovač proto rozlišuje výslovně **skalární Q
proud**. Nevyvozuje se jeden fyzikálně kalibrovaný směr elektromagnetické energie.
Všechny svislé normové proudy a CORR proudy druhého řádku jsou nulové.

## 6. Přesná překážka přípravy na původním nosiči

Položme \(\lambda=1-j\), takže \(\mathcal O/(\lambda)=\mathbb F_5\).
Pro místní nepůlené mezery

\[
D=\mathrm{MAT0}-\mathrm{MAT2},\qquad E=\mathrm{CLK}-\mathrm{CORR}
\]

je nutnou podmínkou B

\[
\operatorname{res}(D)^2+\operatorname{res}(E)^2=0.
\]

C zachovává zbytek každého jednotlivého slotu. Mimo uvedenou množinu
B odmítne a nemůže si tak pozdější přístup samo otevřít. V původním zdroji
#2352 proto může B působit pouze v (0,0) a (2,0); šest ostatních buněk
je blokováno pro libovolnou dobu i přidanou zásobu se zachovanými původními sloty.

Původní liché CLK mají zbytek nula. Nové c má zbytek 4 a −c zbytek 1.
**Přechod k této konkrétní nové přípravě na stejných adresách je nativně
nemožný.** Delší čekání ani větší zásoba nezmění místní invariant.
Přesun informace do nových přijímačů je jiná konstrukce a zákaz ji nevylučuje.

Úplný místní zbytkový rozklad má 425 jednoprvkových a 50 čtyřprvkových tříd,
tedy 475 tříd na 625 zbytkových stavech. Z nich 400 leží mimo resonanční
množinu; pro všech 225 přípustných zbytkových stavů existuje resonantní
celočíselný příklad. Je to úplnost místního zbytkového vztahu, nikoli globální
dosažitelnost všech členů třídy jednou trajektorií.

## 7. Přesná překážka dalšího čtení archivu

Kovariance převzatá z [#2366][s2366] říká: násobení všech MAT slov jednoho
sloupce jednotkou \(j^s\) komutuje s celým F. CLK, CORR a bit se přitom
nemění. Všechny přípustnosti, B větve, místní normy a normové proudy jsou stejné.

Nový důsledek je čtecí: dvě **celé přípravy včetně aparátu**, které jsou
takto svázané, nelze rozlišit žádnou minulostí těchto radiačních a normových
pozorování. Platí to pro libovolně dlouhý běh, také při aktivních B a pro
okamžik ukončení určený toutéž pozorovanou minulostí.

Tak je právě kódována dvojice pamětí nového zapisovače. Samotné přidávání
radiačních referencí tuto hranici neodstraní. Pevná **materiálová reference
ve stejném sloupci**, která se s daty neotočí, souměrnost celé přípravy ruší.
Následující příprava dokazuje, že potom lze skutečně číst.

## 8. Nativní porovnávač s Q=34 pro oba počáteční bity

Na toru 2×4 položme \(u=j^k\), \(v=j^r\). Reference r je pevná kalibrace,
k jsou data. Všechny neuvedené sloty jsou nulové:

| Buňka | MAT0 | MAT2 | CLK | CORR |
|---|---|---|---|---|
| (0,0) | u | −u | 2J | 0 |
| (0,1) | −v | −v | 2J | 0 |
| (1,0) | 0 | 0 | 0 | −rho |

Celé účty jsou

\[
(M,R,H,Q)=(-2j^r,\ 4J-\rho,\ 5+8\Theta,\ 34).
\]

Pro p=0 skutečný první C při k=r zasáhne materiál a zablokuje B paritou.
Při k≠r C odmítne a pravý B1 vytvoří CORR=\(\rho\). Druhý původní C
přenese tento rozdíl do souseda: jeho slovo zůstane −rho při rovnosti
a změní se na −rho² při nerovnosti. Zpětné působení na data je započtené.

**Tento dvoutikový popis neplatí při p=1.** Následný oddělený přepočet
našel společný pevný čas 10:

| Počáteční p | k=r | k≠r |
|---|---|---|
| 0 | −rho | −rho⁴ |
| 1 | −rho | −rho² |

Na témže skutečném portu tak pro všech 50 příprav platí

\[
k=r\quad\Longleftrightarrow\quad \mathrm{CORR}(1,0;10)=-\rho.
\]

Je to tříslovný kód s jednou společnou třídou nerovnosti. Nativní sloučení
obou nerovnostních slov do jediné výsledné hodnoty se nepředstírá.

Nejmenší úplná perioda je 30 pro p=0 a pro rovnost při p=1, ale 70 pro
nerovnost při p=1. Po 30 ticích se v poslední třídě již vrátí paměť,
ale nikoli dvě pomocná CLK: mají hodnoty \(J^2,1-\rho^2\) místo \(2J,0\).
Právě sledování celého aparátu brání chybnému tvrzení o návratu.

Z \(\operatorname{lcm}(30,70)=210\) plyne samočinné opakování čtení
v časech \(10+210n\) pro oba počáteční bity. Paměť je dočasná a při
úplném návratu se rovněž obnoví; samostatný koncový archiv zatím nevzniká.

### Skutečné navazující rozhodnutí, ale zatím bez koncového archivu

Rozšíření Q=48 přidává nezávislý materiálový rotor D=\(Jj^\ell\).
Při p=0 získané radiační slovo způsobí ve třetím tiku skutečný rozdíl:
rotor je \(\rho^2D\) při rovnosti a \(\rho D\) při nerovnosti. Úplný
přijímač před tímto kontaktem je v obou větvích stejný; liší se jeho
skutečně získaný partner. Záznam tedy už umí působit dál.

Při prvním úplném připraveném návratu po 80 nebo 110 ticích se však rotor
vrátí do původní fáze. Totéž v uvedené konečné třídě ukázal průzkum dalších
20 variant. Výsledek se zachovává; není vydáván za čistou koncovou paměť
ani za obecný zákaz jiné konstrukce.

## 9. Společný izolátor původního zdroje s ostrou cenou Q=8

Původních 30 příprav lze beze změny starých slotů vložit do 4×ny pro
každé sudé ny≥4. Stačí čtyři nové nenulové CLK:

\[
\mathrm{CLK}(0,2)=\mathrm{CLK}(0,n_y-1)=j,\qquad
\mathrm{CLK}(2,2)=\mathrm{CLK}(2,n_y-1)=-j.
\]

Vše ostatní přidané je nula. Pomocný stav je společný všem d,k,p a zůstává
statický. Má \(M=R=0,H=4,Q=8\). Hraniční kontakty původní slova nemění:
pracovní kontakty odmítají paritou a nulové dvojice fixují. Původní zdroj
má přesně staré C/B řezy, periody i proudy.

Minimum je ostré pro řádková rozšíření zachovávající i první starý C řez
při p=1. Každý ze čtyř hraničních CLK partnerů musí být nenulový, jinak
C proti původnímu ±2 přijme a změní jej. Každé nenulové slovo má q≥2,
takže přidané Q≥8. Uvedená příprava tuto mez dosahuje pro každou takovou výšku.

Izolátor sám nic nečte. Je dokonce dokázáno, že **dokonalé zachování všech
starých C/B řezů při řádkovém připojení vylučuje získání fáze k**. Starý
svislý C slovo vždy fixuje či odmítá; zachování jeho hodnoty a součtu C
nutně fixuje i partnera. Přes řez tedy informace neprojde. Úspěšná čtečka
musí připustit dočasné zpětné působení. Navíc v celé této geometrii ještě
po prvním tiku žádná nová buňka k nezná; jeden tik nestačí.

## 10. Co přesně zbývá spojit

Nejkonkrétnější další konstrukční třída je řádkové rozšíření na torus
\(4\times n_y\): zachovává původní 32 slov na starých adresách a přidává
společnou zásobu s připraveným relativním čtením v nových buňkách.
V této geometrii vede přístup k původní fázi přes dva dovolené sudé
CLK/MAT porty. Optimální izolátor dovoluje ponechat ostatní spojení pod
kontrolou. Rozšíření šířky by mohlo vytvořit nové vodorovné kontakty
k původnímu CORR a uvedené omezení přístupových cest se na ně netvrdí.

Musí vzniknout jeden celý běh F, který dočasně otevře spojení, přenese
informaci do relativní paměti, skutečně ji použije a po stanoveném počtu
tiků vrátí pomocné zásoby do výslovně určeného stavu. Příprava ani řadič
nesmějí obsahovat předem spočtené znaménko. Oba počáteční bity, všechny
materiály a všechny vyhlášené paměťové vstupy musejí sdílet stejný zákon.
Toto je konkrétní další pracovní třída, nikoli dodatečně vymyšlená definice
všech možných RF-READ-L1 přístrojů.

Přilepit porovnávač až po 312 ticích by znovu zavedlo vnější přepnutí.
Přiložit pevnou materiálovou referenci hned zpočátku zase mění partnery,
parity a původní trajektorii. Celá společná rovnost proto potřebuje nový
důkaz; nelze ji dostat pouhým složením dvou obrázků nebo výstupních tabulek.

V tomto kole jsme navíc vyčerpali dvě přesně vymezené rodiny nástavců:
2500 připravených CLK nástavců do 420 tiků a 900 nástavců s aktivními
materiálovými přijímači do 1560 tiků. Při požadavku úplného návratu
původních slotů nevznikly disjunktní paměťové výstupy pro oba směry všech
30 vstupů. Celkem šlo o 5 501 332 skutečně provedených tiků; po úplném
návratu se zbytek konečného okna přesně doplnil periodicitou.
Žádná dolní mez pro obecný přístroj z tohoto konečného neúspěchu neplyne.

## 11. Co bylo skutečně ověřeno

| Kontrola | Skutečný rozsah |
|---|---|
| Nový autonomní zapisovač | 750 vstupů, 234000 tiků v každé ze dvou různých implementací |
| Celá normální návratová mapa | 3750 stavů; skutečné 1/2tikové C/B přechody a proudy |
| Srovnání implementací | 750 posunů, účtů Q, čtveřic Q/H proudů, B počtů a úplných period |
| Místní invarianty | 625 zbytkových stavů, 2500 integrálních příkladů a 425 resonančních hran |
| Zákaz šesti starých B | 60 rozšířených běhů, 1920 tiků, 11520 kontrol |
| Izolátor Q8 | 120 úplných period, 1520 tiků, výšky 4,6,8,10 |
| Předchozí řadiče #2360–#2366 | Celé periody 8 WRITE, 50 SELECT, 4 přenosů, 50 Q47 a 50 Q28 příprav |
| Nativní porovnávač | 25 Q32, 25 Q34, 125 Q48 příprav; samostatně všech 50 příprav Q34 s oběma bity |
| Návraty Q34 pro oba bity | 2300 tiků; nejmenší periody 30/70, společný návrat 210 |
| Vymezené neúspěšné nástavce | 3400 různých příprav, dvě uvedená konečná okna |

Oba hlavní kódy jsou aritmeticky odlišné: první čtyři koeficienty v bázi j,
druhý pět celých stopových souřadnic v bázi rho. Každý sám kontroloval
úplné koncové stavy, účty a vratnost. Dodatečné srovnání nepředstírá
porovnání všech bajtů všech mezilehlých trajektorií.

Jedna chybná pomocná četnost B v prvním auditu a oprava pomocného účtového
vzorce v druhém auditu jsou popsány v [záznamu ověření](VERIFICATION.md).
Příprava, zákon F ani požadovaná koncová mapa se tím neměnily. Jde o
přiznaný výzkum se znalostí výsledků, nikoli zpětně předregistrovanou sondu.

Vše zůstává NON-CANONICAL. Dokázaná nová připravená mapa, konečné přepočty,
její přesné překážky a dosud nesestrojené propojení mají odlišný stav.

[s2352]: https://github.com/mathorn1973/twist-j/tree/1317209e2fa3a8165513d9910f866e9348dc09e6/probes/P-H3-REFERENCE-CIRCULATION-2
[s2366]: https://github.com/mathorn1973/twist-j/blob/39cad26fa56e1064387db56b2d17652b55c851df/probes/P-H3-AUTONOMOUS-CONTROL-HANDOFF-1/PROOF-NATIVE.md
