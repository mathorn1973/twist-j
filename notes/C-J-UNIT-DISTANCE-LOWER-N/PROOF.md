# Jednotkové vzdálenosti v pevném Q(ζ₅): dolní mez a ostrý logaritmický řád oken

**Harmatika · 26. prosince 2026 · NON-CANONICAL · candidate-T**

Owner: A. M. Thorn / Codex UNIT-DISTANCE-LOWER-20261226. Action layer: L1 scalar arithmetic.
Pracovní důkaz: **candidate-T**. Konečné kontroly: **candidate-C**. Bez lidské a vnější nezávislé oponentury. Nejde o změnu kánonu ani o tvrzení světové novosti.

Navázání: [TWIST-J #2405](https://github.com/mathorn1973/twist-j/pull/2405), při čtení otevřený návrh, hlava **6805cfdbf9d0698b32e3b290b0b0e0baaa1559a9**. Použity [PROOF.md](https://github.com/mathorn1973/twist-j/blob/6805cfdbf9d0698b32e3b290b0b0e0baaa1559a9/notes/C-J-UNIT-DISTANCE-TOWER-N/PROOF.md) a [PREREG.md](https://github.com/mathorn1973/twist-j/blob/6805cfdbf9d0698b32e3b290b0b0e0baaa1559a9/notes/C-J-UNIT-DISTANCE-TOWER-N/PREREG.md). Git blob důkazu: `9dae3d0d2c26bb88068d1822ed0052b5076f7aaa`.

Harmatické čtení zde znamená přesné rozlišení bodů, směrů, orientovaných výskytů hran, neuspořádaných hran a jejich čtení; úplná použitá definice je v § 8.

## 1. Výsledek

Označme $j=\zeta_5$, $K=\mathbb Q(j)$, $\mathcal O=\mathbb Z[j]$ a $\sigma_a(j)=j^a$. Zachováme přesně okna a směry z #2405:

$$
W(R,D)=\{x\in D^{-1}\mathcal O:|\sigma_1(x)|\le R,\ |\sigma_2(x)|\le R\},
\qquad
U_D=\{u\in D^{-1}\mathcal O:|\sigma_1(u)|=1\}.
$$

$D\ge1$ je celé číslo. $\nu(X)$ počítá **neuspořádané** dvojice různých bodů vzdálených jedna v hlavním vnoření $\sigma_1$. Položme $n_D=|W(4,D)|$, $e_D=\nu(W(4,D))$.

**Věta A [candidate-T].** Každý bod $x\in W(3,D)$ má v $W(4,D)$ právě $|U_D|$ jednotkových sousedů. Proto

$$
\boxed{
\frac{|U_D|}{2}\left(2\left\lfloor\frac{3D}{4}\right\rfloor+1\right)^4
\le e_D\le\frac{|U_D|}{2}n_D.
}
\tag{1}
$$

Pro $D=341=11\cdot31$ je $|U_D|=810$ a

$$
\boxed{e_{341}\ge405\cdot511^4=27\,614\,591\,539\,605.}
\tag{2}
$$

**Věta B [candidate-T].** Je-li $D=\prod_{r=1}^m p_r$ součin různých prvočísel $p_r\equiv1\pmod5$, potom

$$
|U_D|=10\cdot9^m,\qquad e_D=\Theta(n_D9^m),\qquad n_D=\Theta(D^4),
\tag{3}
$$

s absolutními konstantami nezávislými na volbě prvočísel a na $m$.

Jsou-li $p_r$ **první** prvočísla $1\pmod5$ v rostoucím pořadí a $D_m=\prod_{r\le m}p_r$, $n_m=n_{D_m}$, $e_m=e_{D_m}$, platí

$$
\boxed{
e_m=n_m\exp\!\left[\left(\frac{\log3}{2}+o(1)\right)
\frac{\log n_m}{\log\log n_m}\right]
=n_m^{\,1+\frac{\log3/2+o(1)}{\log\log n_m}}.
}
\tag{4}
$$

Všechny logaritmy jsou přirozené. Rovnost (4) popisuje asymptotický řád, nikoli přesný počet hran.

**Věta C [candidate-T].** Horní mez #2405 lze pro všechna jeho okna s celým $R\ge4$ zpřesnit na

$$
\boxed{
\nu(W(R,D))\le n\exp\!\left[\left(\frac{\log3}{2}+o(1)\right)
\frac{\log n}{\log\log n}\right],\qquad n=|W(R,D)|\longrightarrow\infty.
}
\tag{5}
$$

Člen $o(1)$ lze volit jednotně přes tato okna. Rodina v (4) tedy dosahuje hlavní konstanty horní meze (5). Tato ostrost se týká **diskových oken s kontrolou obou vnoření**; nedokazuje extremální mez pro všechny konečné podmnožiny $K$.

## 2. Proč jeden jednotkový směr zůstane jednotkový v obou vnořeních

Komplexní sdružení je $c=\sigma_4$ a komutuje se všemi $\sigma_a$. Pokud $|\sigma_1(u)|=1$, pak prostota vnoření dává $u\,c(u)=1$ v tělese $K$. Odtud

$$
|\sigma_a(u)|^2=\sigma_a(u\,c(u))=1
$$

pro každé $a$. To je A1 z #2405; nejde o předpoklad, že pouze přibližně shodné délky jsou stejné.

Pro $x\in W(3,D)$ a $u\in U_D$ zůstává $x+u\in D^{-1}\mathcal O$ a trojúhelníková nerovnost dává pro $a=1,2$

$$
|\sigma_a(x+u)|\le|\sigma_a(x)|+|\sigma_a(u)|\le3+1=4.
$$

Tedy $x+u\in W(4,D)$. Různá $u$ dávají různé sousedy a žádné $u$ není nula. Obráceně každý jednotkový soused $y\in W(4,D)$ určuje $u=y-x\in U_D$. Stupeň vnitřního bodu je tudíž **přesně** $|U_D|$.

Stejný důkaz dává $W(R-1,D)+U_D\subseteq W(R,D)$ pro každé reálné $R\ge1$, s přirozenou definicí $W(0,D)=\{0\}$.

## 3. Od sousedů k hranám: kde se bere polovina

Uvažujme množinu orientovaných výskytů

$$
I_D=\{(x,x+u):x\in W(3,D),\ u\in U_D\}.
$$

Její velikost je $|W(3,D)||U_D|$. Zapomenutí pořadí pošle každý výskyt na hranu v $W(4,D)$. Jedna hrana může mít v $I_D$ jeden nebo dva vzory, podle počtu svých konců v $W(3,D)$. Nikdy jich nemá více než dva. Proto

$$
e_D\ge\frac12|W(3,D)||U_D|.
\tag{6}
$$

**Pozor:** $I_D$ nemusí být uzavřena na obrácení orientace. Polovina v (6) je dolní mez z nejvýše dvojnásobného započtení, nikoli tvrzení, že všechny výskyty v $I_D$ tvoří úplné dvojice. Na množině všech orientovaných hran vnějšího okna už obrácení tvoří přesné dvojice.

Položme $M=\lfloor3D/4\rfloor$. Každá čtveřice celých koeficientů $|a_i|\le M$ dává bod

$$
x=\frac{a_0+a_1j+a_2j^2+a_3j^3}{D}\in W(3,D),
$$

protože v každém vnoření $|\sigma_a(x)|\le\sum_i|a_i|/D\le4M/D\le3$. Čtveřice jsou různé body, jelikož $1,j,j^2,j^3$ je báze. Tím

$$
|W(3,D)|\ge(2M+1)^4.
\tag{7}
$$

Koeficientová krychle funguje i pro poloměr 3: omezení $R\ge4$ v B2 původního důkazu bylo potřebné až k další nerovnosti $M\ge D$, nikoli k samotnému vložení krychle. Rovnice (6), (7) a stupňová horní mez #2405 dokazují (1).

## 4. Přesný počet směrů a zobecnění na m prvočísel

Pro úplnost shrňme argument A2 z #2405. Používá klasické skutečnosti: okruh celých čísel je $\mathbb Z[j]$, číslo tříd je jedna, kořeny jednotky jsou $\mu_{10}=\{\pm j^r\}$ a Kroneckerovu větu o celých číslech se všemi sdruženými hodnotami na jednotkové kružnici. Tyto obecné věty nejsou výsledkem konečného ověřovače.

Rovnost $u\,c(u)=1$ vynucuje u každého prvoideálu $P$

$$v_P(u)+v_{c(P)}(u)=0.$$

Nenulové exponenty jsou proto možné jen tam, kde $c(P)\ne P$. V $K$ se to děje právě nad racionálními prvočísly $p\equiv1\pmod5$. Nad takovým $p$ leží čtyři různé prvoideály tvořící **dvě sdružené dvojice**. Prvočíslo 5 ani ostatní zbytkové třídy nepřispívají.

Vyberme generátor $\pi_p$ jednoho prvoideálu a položme

$$
\beta_p=\frac{\pi_p}{c(\pi_p)},\qquad
\gamma_p=\sigma_2(\beta_p).
$$

Každý směr má jednoznačný zápis

$$
u=\zeta\prod_{p\equiv1\ (5)}\beta_p^{a_p}\gamma_p^{b_p},
\qquad \zeta\in\mu_{10},\quad |a_p|,|b_p|\le v_p(D).
\tag{8}
$$

Exponenciální data určují prvoideálové valuace; zbytek je celá jednotka relativní normy jedna a Kroneckerova věta jej omezí na $\mu_{10}$. Podmínka $Du\in\mathcal O$ je přesně uvedená mez exponentů. Tudíž

$$
|U_D|=10\prod_{p\equiv1\ (5)}(2v_p(D)+1)^2.
\tag{9}
$$

Pro bezčtvercové $D=\prod_{r=1}^m p_r$ má každý ze dvou exponentů u každého prvočísla tři možnosti $-1,0,1$. Výsledkem je $10(3\cdot3)^m=10\cdot9^m$, nikoli $10\cdot3^m$.

Pro $D=341$ tedy máme 810 **orientovaných** směrů neboli 405 dvojic $\{u,-u\}$. Součin $3D=1023$ dává $M=255$, délku koeficientového intervalu 511 a (2).

Pro obecný součin dostáváme přesně

$$
5\cdot9^m\left(2\left\lfloor\frac{3D}{4}\right\rfloor+1\right)^4
\le e_D\le5\cdot9^m n_D.
\tag{10}
$$

## 5. Počet bodů a asymptotika

### 5.1 Celočíselné meze bez geometrické aproximace

Pro $x=\sum_{i=0}^3 x_i j^i$ platí stopová identita

$$5x_i=\operatorname{Tr}(xj^{-i})-\operatorname{Tr}(xj).$$

Jestliže jsou všechna vnoření $x$ omezená poloměrem $R$, oba členy vpravo mají absolutní hodnotu nejvýše $4R$, tedy $|x_i|\le8R/5$. Pro $W(4,D)$ z toho a z vnitřní krychle plyne

$$
(2D+1)^4\le n_D\le\left(2\left\lfloor\frac{32D}{5}\right\rfloor+1\right)^4\le(14D)^4.
\tag{11}
$$

Pro celé $D\ge1$ současně $2\lfloor3D/4\rfloor+1\ge D$ (pro $D=1$ přímo, pro $D\ge2$ z $2\lfloor3D/4\rfloor+1\ge3D/2-1$). S (10) tedy

$$
\boxed{\frac{5}{14^4}\,n_D9^m\le e_D\le5n_D9^m.}
\tag{12}
$$

To dokazuje (3) i přesný vztah

$$\log(e_D/n_D)=m\log9+O(1).\tag{13}$$

### 5.2 První prvočísla v řadě 1 modulo 5

Zde používáme jako známý pramen větu o rozložení prvočísel v aritmetických posloupnostech [P]. Pro pevný modul 5 dává

$$p_m\sim4m\log m,\qquad \log D_m=\sum_{r\le m}\log p_r\sim m\log m.$$

Podle (11)

$$
\log n_m=4\log D_m+O(1)\sim4m\log m,\qquad
m=\left(\frac14+o(1)\right)\frac{\log n_m}{\log\log n_m}.
$$

Dosazení do (13) dává (4), neboť $\log9/4=\log3/2$.

**Předpoklad zde zvoleného odvození:** používáme první prvočísla. Obecně stačí $\log D_m\sim m\log m$; například každé druhé prvočíslo řady také dává stejnou konstantu. Pro libovolně řídce vybraných $m$ prvočísel platí (10)–(13), ale nelze z nich vyvodit stejnou rovnost (4) v závislosti na $n$. Jmenovatel může narůst mnohem rychleji.

### 5.3 Volitelná geometrická velikost okna

Pro pevné $R>0$ lze také použít obvyklé počítání bodů mřížky pomocí základních rovnoběžnostěnů:

$$
|W(R,D)|=\frac{4\pi^2R^4}{5\sqrt5}D^4+O_R(D^3).
\tag{14}
$$

Důvod: mřížka $(\sigma_1,\sigma_2)(\mathcal O)\subset\mathbb C^2$ má základní objem $2^{-2}\sqrt{125}=5\sqrt5/4$; součin dvou disků má objem $\pi^2R^4$. Buňky, které ovlivní chybu při porovnání s objemem, leží v pásu pevné šířky podél hranice zvětšeného okna a je jich $O_R(D^3)$. Číselná aproximace $\pi$ ani odmocnin není potřebná k ověřovači nebo k (4).

Například $|W(3,D)|/|W(4,D)|\to81/256$. Z (6) tak plyne silnější asymptotická dolní konstanta

$$
e_D\ge\left(\frac{81}{256}+o(1)\right)\frac{|U_D|}{2}n_D.
$$

Tato nerovnost stále není přesnou asymptotickou rovností počtu hran.

## 6. Zpřesnění horní meze: shodná hlavní konstanta

Původní B2 dává pro každé $\varepsilon>0$ horní mez $C_\varepsilon n^{1+\varepsilon}$. Následující elementární odhad zpřesňuje její závislost na jmenovateli.

Položme

$$F(D)=\prod_{p\equiv1\ (5)}(2v_p(D)+1)^2.$$

Pro $D\to\infty$ tvrdíme

$$\log F(D)\le(2\log3+o(1))\frac{\log D}{\log\log D}.\tag{15}$$

**Důkaz.** Označme $L=\log D$ a $y=L/(\log L)^3$. Prvočísla rozdělíme na $p\le y$ a $p>y$. Pro dostatečně velké $D$ je $y>1$.

U malých prvočísel využijeme jen jejich počet nejvýše $y$ a $v_p(D)\le L/\log2$. Jejich souhrnný příspěvek k $\log F(D)$ je nejvýše

$$
2y\log(2L/\log2+1)=O\!\left(\frac{L}{(\log L)^2}\right)
=o\!\left(\frac{L}{\log L}\right).
$$

U velkých prvočísel platí pro každé celé $a\ge1$ nerovnost $2a+1\le3^a$ (snadná indukce). Součet jejich exponentů je nejvýše $L/\log y$, protože $\sum a\log p\le L$. Jejich příspěvek proto nepřevýší

$$
2\log3\sum_{p>y}v_p(D)
\le2\log3\frac{L}{\log y}
=(2\log3+o(1))\frac{L}{\log L}.
$$

Součet obou mezí dokazuje (15); ani zde nepotřebujeme odhad hustoty prvočísel.

Nyní #2405 dává $\nu(W(R,D))\le5F(D)n$ a pro celé $R\ge4$ také $n\ge(2D+1)^4>D^4$. Funkce $t/\log t$ je pro $t>\mathrm e$ rostoucí. Proto pro rostoucí $D$

$$
\frac{\log D}{\log\log D}
\le\left(\frac14+o(1)\right)\frac{\log n}{\log\log n},
$$

a (15) dokazuje (5). Jednotnost v $R,D$ lze vyjádřit takto: pro každé $\delta>0$ existuje $N_\delta$, aby pravá strana (5) s koeficientem $\log3/2+\delta$ platila pro každé uvedené okno s $n\ge N_\delta$. Konečně mnoho malých $D$ se zahrne zvětšením $N_\delta$, neboť pro ně je $F(D)$ omezené. Tím je pokryt i případ $D$ pevné a $R\to\infty$. □

Věta (4) zároveň ukazuje, že koeficient $\log3/2$ v takové jednotné horní mezi nelze snížit. **Pevné těleso tak nevynucuje lineární počet hran, jestliže smí růst jmenovatel.** Pevný jmenovatel naopak dává lineární mez $5F(D)n$.

## 7. Porovnání s Erdősovou konstrukcí

Erdősův článek [E], věta 2, dává řád $n^{1+c/\log\log n}$. Následující běžná konkretizace vysvětluje konstantu $\log2$, uváděnou rovněž v [T]. Nechť $Q$ je součin prvních $r$ prvočísel $1\pmod4$. Rozklad v Gaussových celých číslech dává $r_2(Q)=4\cdot2^r$ řešení $a^2+b^2=Q$. V čtvercové mřížce o straně $2\lceil\sqrt Q\rceil$ má každý takový posun řádově $Q$ výchozích bodů. Po přeměření délek faktorem $Q^{-1/2}$ získáme $n=\Theta(Q)$ bodů a $\Theta(n2^r)$ jednotkových hran. Jelikož $\log Q\sim r\log r$, hlavní konstanta je $\log2$.

| Konstrukce | Směry | Počet bodů | Konstanta u $\log n/\log\log n$ v $\log(\nu/n)$ |
|---|---:|---:|---:|
| Zde: pevné $\mathbb Q(j)$, racionální jmenovatel $D$, první $m$ prvočísla $1\pmod5$ | $10\cdot9^m$ | $\Theta(D^4)$ | $\log3/2$ |
| Obdobná racionální konstrukce v pevném $\mathbb Q(i)$, první $m$ prvočísla $1\pmod4$ | $4\cdot3^m$ | $\Theta(D^2)$ | $\log3/2$ |
| Klasická čtvercová mřížka přeměřená pomocí $Q^{-1/2}$ | $4\cdot2^r$ | $\Theta(Q)$ | $\log2$ |

Protože $\sqrt3<2$, máme $\log3/2<\log2$. Rodina plných racionálních oken $W(R,D)$ klasickou konstrukci nepřekonává. **Rozdíl však není cenou za pevné těleso.**

### 7.1 Otočení zachová klasickou konstrukci v Q(i)

Vyberme $\alpha\in\mathbb Z[i]$ s $\alpha\overline\alpha=Q$ (součin po jednom gaussovském prvočiniteli nad každým $p\mid Q$). Dělení mřížky prvkem $\alpha$ má stejný účinek na všechny vzdálenosti jako násobení $Q^{-1/2}$, doplněné o otočení. Celá výsledná množina leží v pevném $\mathbb Q(i)$ a stále dosahuje konstanty $\log2$.

### 7.2 Konstanta log 2 přímo v pevném Q(ζ₅)

Toto je pracovní doplnění při oponentuře, bez nároku novosti. Nechť $D=\prod_{r\le m}p_r$, kde $p_r$ jsou první prvočísla $1\pmod5$. Pro generátory z § 4 zvolme

$$\eta_p=\pi_p\sigma_2(\pi_p),\qquad \eta=\prod_{p\mid D}\eta_p.$$

Absolutní norma generátoru je $p$ (je kladná, neboť $K$ je zcela imaginární), takže

$$\eta_p c(\eta_p)=\prod_{a=1}^4\sigma_a(\pi_p)=p,\qquad \eta c(\eta)=D.$$

Všechna vnoření $\eta$ mají tudíž délku $\sqrt D$. Definujme jiná okna

$$V(R,\eta)=\{x\in\eta^{-1}\mathcal O:|\sigma_1(x)|,|\sigma_2(x)|\le R\}.$$

Násobení $\eta$ dává bijekci $V(R,\eta)\to W(R\sqrt D,1)$, protože v obou vnořeních pouze otočí a přeměří disk. Pro pevné kladné $R$ je proto $|V(R,\eta)|=\Theta(D^2)$: horní a dolní koeficientové krychle z § 3 a 5 mají stranu řádu $\sqrt D$.

Nad každým $p$ obsahuje $(\eta_p)$ právě jeden prvoideál z každé sdružené dvojice. V klasifikaci (8) je podmínka $\eta u\in\mathcal O$ nyní přesně $a_p,b_p\in\{-1,0\}$. V prvním ideálu totiž dovoluje exponent nejméně $-1$, v jeho protějšku nejméně nula, a oba exponenty jsou opačné. Mimo zvolená prvočísla jsou nulové. Tím

$$|U_\eta|:=|\{u\in\eta^{-1}\mathcal O:u c(u)=1\}|=10\cdot4^m.$$

Stejný argument posunu dává $V(3,\eta)+U_\eta\subseteq V(4,\eta)$. Proto pro $N_m=|V(4,\eta)|$ a $E_m=\nu(V(4,\eta))$ máme

$$N_m=\Theta(D^2),\quad E_m=\Theta(N_m4^m),\quad
E_m=N_m\exp\!\left[(\log2+o(1))\frac{\log N_m}{\log\log N_m}\right].$$

**Konstanta $\log2$ je tedy dosažitelná v témže pevném $K=\mathbb Q(j)$.** S větou C není spor: $D/\eta=c(\eta)\in\mathcal O$ dává $\eta^{-1}\mathcal O\subset D^{-1}\mathcal O$, ale tato podmřížka má index $D^2$. Odpovídající pevné okno obsahuje $\Theta(D^2)$ bodů, nikoli $\Theta(D^4)$. Jde o vybranou řidší podmnožinu $W(4,D)$, ne o celé okno. Klíčový předpoklad $n>D^4$ z § 6 se na ni nevztahuje.

Tím je i konkrétně vyvráceno rozšíření konstanty $\log3/2$ na všechny konečné podmnožiny $K$. O obecné nejlepší konstantě nebo horní mezi $n^{1+o(1)}$ pro všechny takové podmnožiny tento dodatek nerozhoduje.

Výsledek rovněž není konstrukcí $n^{1+\varepsilon_0}$ s pevnou kladnou $\varepsilon_0$. V (4) přídavek k exponentu klesá k nule. Mechanismus rostoucího stupně tělesa z [R] a § 5 původního PROOF.md je jiný. Obecné vnoření vnitřního okna pomocí jednotkových posunů už je popsáno v [R], § 2.1; zde je konkrétně provedeno pro dané $K,D$ a spojeno s přesným počtem směrů a ostrým řádem těchto oken. Novost se nenárokuje.

## 8. Harmatické čtení: co musíme zachovat

**Nosič a rovnost.** Bod je prvek $D^{-1}\mathcal O$ s jednoznačnou čtveřicí celých koeficientů po vynásobení $D$. Směr je nenulový rozdíl dvou bodů s relativní normou jedna. Orientovaná hrana je uspořádaná dvojice bodů; shoda směrů sama o sobě není shodou výskytů hran. Povoleny jsou posuny $x\mapsto x+u$ s uvedeným oborem přípustnosti. Nevkládáme do stavu neudanou historii ani fyzikální výklad.

Na celé množině orientovaných hran vnějšího okna působí klíč

$$k(x,u)=(x+u,-u),\qquad k^2=1.$$

Nemá pevný výskyt: ten by vyžadoval $u=0$. Po výběru jedné orientace každé hrany, například lexikograficky podle koeficientů, je skalární inventář

$$e_D:e_D=e_D\ell,\qquad E=2e_D,\quad R=0,\quad B=e_D.$$

Nulový účinek $R$ tedy nemaže existenci hran. Dělení celkového počtu orientovaných výskytů dvěma je zde podloženo **konkrétní involucí**, nikoli pouhou shodou dvou počtů. Na omezeném $I_D$ z § 3 obrácený výskyt může chybět; proto tam máme nerovnost.

Přesná hlavní hodnota $\sigma_1(x)$ určuje prvek $K$ jednoznačně, ale samotná délka $|\sigma_1(x)|$ takovou úplnou informací není. K povolení kroku uvnitř okna používáme celý bod a obě vnoření. Čtyři souřadnice zachovávají i tuto kontrolu. Nejde o tvrzení, že dva různé algebraické body mají totožnou komplexní hodnotu.

Zvětšování $D$ mění dostupnou zásobu směrů a hustotu nosiče; nemění těleso. Devítka za každé prvočíslo je počet voleb ve dvou párech prvoideálových exponentů. Není novým fyzikálním zákonem ani důkazem dalších tvrzení harmatiky.

## 9. Přesný celočíselný ověřovač a výsledky

Soubor `verify.py` používá pouze celá čísla, standardní knihovnu Pythonu a redukci modulo $1+j+j^2+j^3+j^4$. Nic nestahuje. Generátory prvoideálů hledá sám v malé koeficientové krychli; jejich normu i čtyři různé sdružené prvoideály kontroluje přesně. Horní mez hledání je vlastností tohoto konečného běhu, nikoli obecnou existenční větou.

Pro $a=(a,b,c,d)$ využívá nezávisle rozepsanou identitu

$$
a\overline a=s+t\phi,\quad \phi=-j^2-j^3,\quad
s=a^2+b^2+c^2+d^2-ab-bc-cd,\quad
t=ab+bc+cd-ac-bd-ad.
$$

Členství $a/D\in W(R,D)$ je přesně celočíselná podmínka

$$A=2R^2D^2-2s-t\ge0,\qquad A^2\ge5t^2.$$

Ověření jednotkového směru je $s=D^2,t=0$, navíc kontrolované obecným násobením čtveřic. Tato dvě vyjádření byla porovnána na 2 401 čtveřicích.

### Výsledky běhu [candidate-C]

| $m$ | $D$ | Počet směrů | Dolní mez hran z (10) |
|---:|---:|---:|---:|
| 0 | 1 | 10 | 5 |
| 1 | 11 | 90 | 3 758 445 |
| 2 | 341 | 810 | 27 614 591 539 605 |
| 3 | 13 981 | 7 290 | 704 975 612 682 624 019 245 |
| 4 | 852 841 | 65 610 | 87 857 063 246 608 458 153 740 158 005 |

U každé rodiny byly vytvořeny všechny prvky z (8), ověřena jejich různorodost, relativní norma, opačné směry a všechny posuny 16 označených vrcholů vnitřní krychle. Pro $D=341$ jde o 12 960 kontrol posunu. Okno je průnikem dvou konvexních těles, takže kontrola vrcholů při pevném posunu zahrnuje celou krychli. Věta pro celé $W(3,D)$ je však doložena obecným důkazem v § 2, nikoli jen těmito vrcholy.

Pro $D=1,2,5,11$ proběhl navíc **úplný výčet jednotkových směrů** v koeficientové krychli $|a_i|\le\lfloor8D/5\rfloor$ a rovnost s konstrukcí. Úplnost této krychle plyne ze stopové identity. U $341$ se úplnost konstrukce opírá o (8)–(9), ne o hrubý výčet celé čtyřrozměrné krychle.

Úplný malý geometrický výčet dal:

- $|W(3,1)|=301$, $|W(4,1)|=891$;
- každý z 301 vnitřních bodů má přesně 10 sousedů ve vnějším okně;
- 3 010 orientovaných výskytů vychází z vnitřního okna;
- vnější okno má 6 280 orientovaných výskytů, tedy 3 140 hran;
- stejných 3 140 hran dal přímý test všech neuspořádaných dvojic bodů.

**Rozsah:** nebyly vyčísleny všechny body ani všechny hrany $W(4,341)$. Číslo v (2) je dokázaná dolní mez. Konečný běh neověřuje větu o rozložení prvočísel ani limitu (4). Kontrola dvěma reprezentacemi od téhož autora není nezávislou oponenturou.

Spuštění z kořene repozitáře:

```sh
python3 notes/C-J-UNIT-DISTANCE-LOWER-N/verify.py
```

Použij běžný režim Pythonu bez `-O`, aby zůstaly zapnuté kontrolní příkazy `assert`. Porušení předpovědi nebo programová chyba ukončí běh nenulově. Úspěšný běh vypíše `PASS` a přesné výsledky; záznam je v `EXPECTED.json`. Soubor `DIRECTIONS341.csv` obsahuje všech 810 čtveřic $341u$ pro porovnání celých množin s druhým ověřovačem; lze jej obnovit volbou `--directions-csv`.

Přesné příkazy, rozsah běhů a otisky souborů jsou v [RUN.md](RUN.md). Výsledek týmové kontroly a opravy jsou v [REVIEW.md](REVIEW.md). Druhý samostatně napsaný celočíselný ověřovač [review_verify.py](review_verify.py) používá jinou reprezentaci a vyčerpávající řešení normové rovnice, včetně $D=341$.

## 10. Prameny a hranice závěru

- **[S]** TWIST-J #2405, PROOF.md a PREREG.md na přesném commitu uvedeném v úvodu. Převzaty definice, klasifikace směrů a původní stupňová horní mez. Nové odvození zde doplňuje konkrétní dolní mez a zpřesněný řád oken.
- **[P]** Noam Elkies, [Math 229: Introduction to Analytic Number Theory, Fall 2026](https://people.math.harvard.edu/~elkies/M229.26/index.html), formulace věty o prvočíslech v aritmetických posloupnostech. Použita jako známá obecná věta, nikoli nově dokázaný výsledek.
- **[E]** P. Erdős, [On sets of distances of n points](https://users.renyi.hu/~p_erdos/1946-03.pdf), American Mathematical Monthly 53 (1946), 248–250, věta 2.
- **[T]** Terence Tao, [A digestion of unit distance constructions](https://terrytao.wordpress.com/2026/07/03/a-digestion-of-unit-distance-constructions/), 3. července 2026, úvodní formulace Erdősovy konstrukce a konstanty $\log2$. Počítá orientované dvojice; zdejší $\nu$ počítá neuspořádané hrany. Faktor dva hlavní logaritmickou konstantu nemění.
- **[R]** N. Alon a kol., [Remarks on the disproof of the unit distance conjecture](https://arxiv.org/html/2605.20695v1), arXiv:2605.20695v1, 20. května 2026, § 2.1 (vnoření vnitřního okna), § 7 (Will Sawin, pevná tělesa). Teorie věží těles se zde nepoužívá k důkazu (1)–(5).

**Dokázáno v pracovním textu:** dodatek s konstantou $\log2$ pro algebraické podmřížky uvnitř stejného tělesa; všechny směry jsou dostupné z vnitřního okna; explicitní dolní mez pro 341 a obecné součiny; asymptotika prvních prvočísel; odpovídající hlavní konstanta horní meze diskových oken.

**Rozšíření (5) na všechny konečné podmnožiny $K$ je vyvráceno § 7.2.** Obecná mez $n^{1+o(1)}$ pro všechny takové podmnožiny tím není rozhodnuta a jejich optimální druhý řád není určen.

**Není dokázáno:** přesný počet hran velkého okna, ani jakýkoli fyzikální význam této geometrie. Tato práce neprovádí nový průzkum všech pozdějších výsledků o obecném problému jednotkových vzdáleností.
