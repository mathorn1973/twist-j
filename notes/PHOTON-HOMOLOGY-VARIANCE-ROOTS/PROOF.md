# TWIST-J #2331 · Obraty rozptylu při změně aktivity

**NON-CANONICAL · L3 · periodický pás $L\times1\times1\times1$**

Na $0<y\le1$ je rozdíl rozptylů kladný pro $L=1,2,3$. **Pro každé $L\ge4$ má právě dva jednoduché kořeny.** Znaménka v pořadí od $y=0$ jsou $+,-,+$. Dolní kořen se blíží nule jako $z_0/L$. Horní se blíží zleva ke zlatému poměru $g=(\sqrt5-1)/2$.

Pro prodloužení téže váhy na celé $y>0$ je počet kořenů jiný. U všech lichých $L\ge5$ přibude jeden, u všech sudých $L\ge4$ přibudou dva. Všechny jsou jednoduché. Přesná celočíselná kontrola pokrývá $L=1,\ldots,127$. Níže jsou jednotné důkazy pro $L\ge128$.

Ověřený výchozí stav je revize `1ad0d8a238e31623205a0591e24b813f7683806d` návrhu #2331, tehdy ještě otevřeného. Jeho sonda je dnes v hlavní větvi v adresáři `probes/P-PHOTON-HOMOLOGY-VARIANCE-REVERSAL-1`. Návrh prokazuje obrat při změně délky v pevném Bornově bodě $y=1/2$ a místní výsledek u $g$. Zde se počítají kořeny při změně $y$ za pevné délky. [PR #2331](https://github.com/mathorn1973/twist-j/pull/2331) · [Výchozí odvození](https://github.com/mathorn1973/twist-j/blob/1ad0d8a238e31623205a0591e24b813f7683806d/probes/P-PHOTON-HOMOLOGY-VARIANCE-REVERSAL-1/PREREG.md)

## 1. Přesné vymezení a výsledek

Značím $V_L=\operatorname{Var}_{A}F-\operatorname{Var}_{B}F$, kde $F$ počítá obsazené stěny, $A$ zahrnuje všechny uzavřené řetězce a $B$ pouze řetězce s nulovou homologií v $\mathbb Z_5$. Položím $D=y\,d/dy$ a

$$
 c=1+g,\qquad a=2-g,\qquad b=2+c,\qquad
 r=\frac{1+gy}{1+2y},\quad s=\frac{1-cy}{1+2y},\qquad
 H_L=1+2r^L+2s^L.
$$

Ve vzorcích jsou tři shodné, vzájemně nezávislé příspěvky. V každém je jeden podélný list s volbou $0,\pm1$, která má váhy $1,y^L,y^L$, a $L$ příčných míst s vahami $1,y,y$. Neutralita vynuluje podélný list a příčný součet promítne na nulu modulo pět. Pětičetný filtr dává

$$
 C_L(y)=\frac{(1+2y)^L}{5}H_L(y),\qquad
 \frac{V_L(y)}{3}=\frac{2L^2y^L}{(1+2y^L)^2}-D^2\log H_L(y).
 \tag{1}
$$

Meze v tabulce jsou otevřené. **Obě čísla v každé dvojici mají společný jmenovatel $10^6$.**

| $L$ | Dolní kořen | Horní kořen u $g$ | Další kořeny na $y>1$ |
|---:|---:|---:|---|
| 4 | $160521,160522$ | $294233,294234$ | $2385751,2385752$ a $3585362,3585363$ |
| 10 | $69208,69209$ | $494346,494347$ | $2102007,2102008$ a $10323335,10323336$ |
| 11 | $63430,63431$ | $506367,506368$ | $13294174,13294175$ |
| 12 | $58540,58541$ | $516065,516066$ | $2106986,2106987$ a $12701721,12701722$ |
| 80 | $9346,9347$ | $602552,602553$ | $2137047,2137048$ a $89439261,89439262$ |

Při $y=1/2$ leží délka 10 už za horním kořenem a délka 11 ještě v záporném pásmu. To je obrat #2331. Pro $L=11,12$ dávají postupně $y=1/20,1/10,1/2,3/5$ znaménka $+,-,-,+$.

## 2. Dolní kořen na škále $y=z/L$

Pro $z$ v omezeném intervalu přechází $H_L(z/L)$ k funkci

$$
 H(z)=1+2e^{-az}+2e^{-bz},\qquad a+b=5,\qquad ab=5.
$$

Konvergence platí též pro libovolný pevný počet derivací podle $z$. Plyne to z Taylorova rozvoje $L\log(1+d z/L)$ kolem $1/L=0$ včetně derivací. Podélný člen v (1) je v každém takovém intervalu menší než libovolná pevná mocnina $1/L$ i po konečném počtu derivací. Proto $V_L(z/L)/3\to -G(z)$, kde $G=(z\partial_z)^2\log H$.

Položím $x=az$, $q=b/a$ a $A=2e^{-az}, B=2e^{-bz}$. Pak $G=z a A f(x)/H^2$, kde

$$
 f(x)=x-1-2e^{-x}+q e^{-(q-1)x}(q x-1)
             +2e^{-qx}(qx-1-q)-2q e^{-(2q-1)x}.
 \tag{2}
$$

Použil jsem $(q-1)^2=q$. Pro kontrolu lze před vydělením $aA$ zapsat tentýž čitatel jako $z[a^2A+b^2B+(b-a)^2AB]-(aA+bB)H$.

Funkce $f$ přísně roste na $x\ge0$. Dva členy její derivace, které mohou být záporné, mají záporné části omezené shora čísly $q^2e^{-3+1/q}$ a $2q e^{-3-q}$. Meze vzniknou maximalizací $v e^{-v}$ na $v\ge0$. Z $5/2<q<8/3$, $e^{13/5}>10$ a $e^{11/2}>32$ plyne $f'>1-64/90-1/6=11/90$. Obě exponenciální nerovnosti dávají součty kladných členů Taylorovy řady do čtvrtého, respektive třetího stupně. Dále $f(0)=-5(1+q)$ a $f(x)\to\infty$. Rovnice $f(az_0)=0$ tedy má jediný kladný kořen $z_0$ a ten je jednoduchý.

Přesnější rozvoj vychází z
$$
 H_L(z/L)=H(z)\bigl(1+W(z)/L+O(L^{-2})\bigr),\qquad
 W(z)=\frac{z^2[a(4-a)e^{-az}+b(4-b)e^{-bz}]}{H(z)}.
$$
Zbytek je jednotný na omezených intervalech včetně prvních tří derivací. Z jednoduchosti kořene a dosazení do (1) dostanu
$$
 y_{-,L}=\frac{z_0}{L}+\frac{z_1}{L^2}+O(L^{-3}),\qquad
 z_1=-\frac{(z\partial_z)^2W(z_0)}{G'(z_0)},\qquad
 \frac{755461}{10^6}<z_0<\frac{755462}{10^6}.
 \tag{3}
$$
Meze na $z_0$ ověřuje racionální výpočet v příloze.

## 3. Horní kořen na škále $y=g-z/L$

Platí $r(g)=g, s(g)=0, k=r'(g)=(g-2)/5$. Po vydělení $6L^2 y^L$ má (1) v této škále tvar
$$
 \frac{V_L(g-z/L)}{6L^2(g-z/L)^L}
    =1-k^2\exp\!\left(\frac{1-k}{g}z\right)+O(L^{-1}).
$$
Rozvoj je jednotný na omezeném intervalu $z$ i s první derivací. Hlavní člen pochází z $(r/y)^L$ a z $(D\log r)^2$. Členy s $s^L$ lze odhadovat přímo po derivování mocniny, včetně místa $s=0$. Součiny klesajících mocnin mají v této škále exponenciální útlum. Limitní kořen má nenulovou derivaci, takže
$$
 y_{+,L}=g-\frac{z_*}{L}+O(L^{-2}),\qquad
 z_*=\frac{g\log(1/k^2)}{1-k},\qquad
 \frac{1245304}{10^6}<z_*<\frac{1245305}{10^6}.
$$

## 4. Důkaz počtu kořenů pro $L\ge128$ a $0<y\le1$

### 4.1 Okno $0<z=Ly\le3$

Položím $\tau=1/L$ a $Q(z,\tau)=(\log H_L)'_z+z(\log H_L)''_{zz}$. To je příčný člen z (1) dělený $z$. Definice je hladká pro $0\le\tau\le1/128$, včetně $\tau=0$. V příloze jsou přesnými racionálními intervaly ověřeny tyto tři nerovnosti jednotně v $\tau$.

| Rozsah $z$ | Ověřená nerovnost |
|---|---|
| $[0,13/20]$ | $Q<-1/10^5$ |
| $[13/20,9/10]$ | $\partial_z Q>1/10^5$ |
| $[9/10,3]$ | $Q>1/10^5$ |

Kontrola dělí osu $z$ po $1/400$ a osu $\tau$ po $1/512$. Pro $d=g,-c$ uzavře $L\log((1+dz/L)/(1+2z/L))$ řadou pro $\log(1-v)$ s $v=(2-d)z\tau/(1+2z\tau)$. Součet $1+v/2+v^2/3$ pro $-\log(1-v)/v$ má kladný zbytek nejvýše $v^3/[4(1-v)]$. Exponenciálu ohraničuje řada pro $e^t$ do stupně 36 a geometrická mez zbytku pro $0\le t\le12$. Znaménka a derivace se tak počítají bez zaokrouhlení dovnitř intervalu.

Podélný příspěvek z (1) dělený $z$, i jeho první derivace v $z$, mají absolutní hodnotu nejvýše $18L^3(3/L)^L<1/10^5$. Použije se $z\le3$ v mocnině $z^{L-1}/L^L$ po vydělení, a v její derivaci. Spolu s tabulkou to dává právě jeden jednoduchý obrat z plusu do minusu.

### 4.2 Mezera $3\le Ly,\ y\le1/4$

Píši $R_i=r,s$, $w_i=2R_i^L$, $m_i=L D\log R_i$, $n_i=L D^2\log R_i$. V této oblasti jsou obě $R_i$ kladná. Pro $d_i=g,-c$ a $P_i=(1+d_i y)(1+2y)$ platí
$$
 m_i=-\frac{L(2-d_i)y}{P_i},\qquad
 n_i=-\frac{L(2-d_i)y(1-2d_i y^2)}{P_i^2}.
$$
Máme $H_L\le1+4e^{-8Ly/9}<4/3$, neboť $R_i=1-(2-d_i)y/(1+2y)$. Dále $m_i^2/|n_i|\ge16/5$ a $|m_r|\ge Ly/2$. Z rozvoje
$$
 H_L^2 D^2\log H_L
 =H_L\sum_i w_i n_i+\sum_i w_i m_i^2+w_r w_s(m_r-m_s)^2
$$
plyne $D^2\log H_L\ge (21/128)L^2y^2r^L$, neboť $H_L|n_i|/m_i^2\le5/12$, $w_r=2r^L$ a $H_L^2\le16/9$. Použiji slabší mez $L^2y^2r^L/8$. Podélný člen je menší, protože $r\ge2/3$ a $16(y/r)^L/y^2\le256(3/8)^L<1$. Znaménko je záporné v celé mezeře.

### 4.3 Oblast $1/4\le y\le1$

Označím $\alpha=D\log r$, $U=\alpha^2+D\alpha/L$ a $J=D^2\log H_L/(2L^2r^L)$. Na této oblasti platí
$$
 1/2<r<4/5,\quad |s|/r<3/5,\quad
 1/15\le|\alpha|\le1.
$$
Ze vzorce v §4.2 vychází $d=D\alpha/\alpha=(1-2gy^2)/[(1+gy)(1+2y)]$, $|d|\le1,\ |Dd|\le5$. Proto $U=\alpha^2(1+d/(L\alpha))>1/300$ a $|DU/U|\le2+90/(L-15)<3$.

K odhadu chyby stačí $|D^j r|,|D^j s|\le1$ pro $1\le j\le3$, přímo z jejich zlomků. Položím $T=2r^L+2s^L$, takže $H_L=1+T\ge1$. Součinové pravidlo dává $|D^j R^L|\le L^j|R|^{L-j}$ pro $R=r,s$. Zapsáním $D^2\log(1+T)=D^2T/H_L-(DT)^2/H_L^2$ a jeho derivace vyjdou meze
$$
 \begin{aligned}
 |J-U|&\le E=4(3/5)^{L-2}+16(4/5)^{L-2},\\
 |D(J-U)|&\le L[E+8(3/5)^{L-3}+96(4/5)^{L-3}].
 \end{aligned}
$$
U odhadu druhé derivace je člen se $s^L$ po vydělení $2L^2r^L$ nejvýše $4(3/5)^{L-2}$. Součinové členy dají dohromady nejvýše $16(4/5)^{L-2}$.

V odhadu derivace vzniká po odečtení $2D^3r^L$ čtveřice členů $2D^3s^L,-T D^3T/H_L,-3 DT D^2T/H_L^2,2(DT)^3/H_L^3$ a derivace jmenovatele $r^L$. Obě meze jsou pod $1/10^4$ od $L=128$, a tedy $J>1/400, |DJ/J|<5, J<3$.

Podélný člen po stejném vydělení je $f=(y/r)^L/(1+2y^L)^2$. Na $[1/4,3/4]$ má $D\log f=L(1-\alpha)-4Ly^L/(1+2y^L)>L/2$. Poměr $f/J$ tedy přísně roste. Na levém kraji je pod jedničkou podle §4.2. Pro $3/4\le y\le1$ platí $r(y)\le3/5$, a tedy $f\ge(5/4)^L/9>3>J$. Vzniká právě jeden jednoduchý obrat z minusu do plusu.

## 5. Celá kladná osa a vliv sudosti

Ponechám stejný soubor vah a vezmu $u=1/y\in(0,1)$, $D=u\partial_u$ v tomto oddílu. Druhá logaritmická derivace má po převrácení proměnné stejné znaménko. Položím
$$
 r=\frac{u+g}{u+2},\quad v=-s=\frac{c-u}{u+2},\quad
 H_L=1+2r^L+2\sigma v^L,\quad \sigma=(-1)^L,\quad
 h=\frac{\sqrt{9+4c}-3}{2}.
$$
Podélný člen v $V_L/3$ je nyní $L^2u^L/[2(1+u^L/2)^2]$. $v(h)=h$ a $r(h)<h$. Protože $h<1/2$, je $r(h)<v(h)$ přímo ze vzorců. Pro sudé délky zde přibude jednoduchý kořen
$$
 u=h+\frac{w_*}{L}+O(L^{-2}),\qquad
 w_*=\frac{h\log(4\beta_h^2)}{1-\beta_h},\qquad
 \beta_h=v'(h)=-\frac{b}{(h+2)^2}.
$$
Po vydělení $V_L/3$ číslem $L^2u^L/2$ je limitní průběh při $u=h+w/L$ roven $1-4\sigma\beta_h^2 e^{(\beta_h-1)w/h}$. Dosazení pro lichou délku dává všude plus.

Další kořen je pro obě sudosti na škále $y$ úměrné $L$. Píši $P=(c-u)(u+2)$. Přímé derivování dává
$$
 D^2 v^L=\frac{Lbuv^L}{P^2}(Lbu-2c-u^2).
$$
Na $u=w/L$ má převládající člen jednoduchý obrat při $w=2c/b$. Ostatní členy jsou v omezeném okolí tohoto kladného $w$ po vydělení $v(0)^L$ exponenciálně malé, včetně první derivace podle $w$. Vidět to lze z nerovností $r/v<1, u/v<1, v<1$ v okolí nuly a ze součinového pravidla. Vzdálenost kořene ve $w$ od přesného kořene $Lbu-2c-u^2$ je proto exponenciálně malá. Rozvoj jeho převrácené hodnoty dává
$$
 y_{\mathrm{vzd},L}=\frac{\sqrt5}{2}L-\frac{1}{bL}+O(L^{-3}).
$$

### Jednotné vyloučení dalších kořenů pro $L\ge128$

**Rozsah $19/40\le u\le1$.** Podélný člen je nejméně $2 L^2u^L/9$. Píši $m=\max(r,v)\le5/6$ a $U_R=(D\log R)^2+D^2\log R/L$. Na $[19/40,1/2]$ platí $m/u<39/40$, $|U_r|,|U_v|\le1/2$, na $[1/2,1]$ platí $m/u<9/10$, $|U_r|,|U_v|\le5$. Poměry $r/u,v/u$ klesají. Pro příslušné meze derivací stačí $D\log r=u/(u+g)-u/(u+2)$ a $D\log v=-u/(c-u)-u/(u+2)$. Například do $1/2$ platí $|D\log v|\le2/3, |D^2\log v|\le1$, do 1 pak meze $2,5$. Současně $H_L\ge9/10$ a $|D(H_L-1)|\le8Lm^L$. Dosazením do druhé derivace logaritmu je $|D^2\log H_L|/(L^2u^L)\le(5B+80(5/6)^L)(m/u)^L$ pro příslušnou mez $B=1/2,5$. Horní meze $3(39/40)^L,26(9/10)^L$ jsou obě menší než $2/9$. Výsledné znaménko je plus.

**Rozsah $1/4\le u\le19/40$.** Zde $r/v<24/25, v<5/6$. Platí $|D\log r|\le1/3, |D^2\log r|\le1/4, |D^3\log r|\le1/2$ a $1/4\le|D\log v|\le2/3, |D^2\log v|\le1, |D^3\log v|\le2$. Plynou derivováním uvedených zlomků. Položím $J_v=D^2\log H_L/(2L^2 v^L)$ a $m=v^L$. Pak
$$
 \begin{aligned}
 |J_v-\sigma U_v|&\le (24/25)^L/8+64m<1/100,\\
 |D(J_v-\sigma U_v)|&\le (24/25)^L(L/8+1)+300Lm<1.
 \end{aligned}
$$
Pro první členy stačí $|U_r|<1/8, |DU_r|<1, |D\log(r/v)|\le1$. Pro zbytek dosadím $T=H_L-1$, $|T|\le4m, |DT|\le4Lm, |D^j T|\le8L^j m$ pro $j=2,3$, $H_L>1/2$, do vzorců pro druhou a třetí derivaci logaritmu jako v §4.3. Tím vzniknou meze $64m$ a $300Lm$, včetně derivace $v^{-L}$. Proto $J_v$ má znaménko $\sigma$, neboť $U_v\ge 7/128$. Dále $|DJ_v/J_v|\le(4/3+2/L+1)/(7/128-1/100)<L/2$. Vydělený podélný člen je $f_v=(u/v)^L/[4(1+u^L/2)^2]$, který má $D\log f_v>L/2$. Pro liché délky je $f_v-J_v>0$. Pro sudé je $f_v/J_v$ přísně rostoucí, na $u=1/4$ pod jedničkou podle následujícího odstavce a na $19/40$ nad ní podle předchozího. Vzniká jeden jednoduchý kořen pro sudé délky.

**Rozsah $0<u\le1/4$.** Po vynásobení $V_L/3$ kladným $P^2/(2L b u v^L)$ je hlavní člen $-\sigma(Lbu-2c-u^2)$. Vydělený výraz má analytické pokračování do $u=0$. Platí $D^2\log H_L=u[(\log H_L)'+u(\log H_L)'']$, $H_L(0)>0$ a podélný člen po vydělení $u$ obsahuje $u^{L-1}$. Chyba $E$ má $|E|,|\partial_u E|<1$. Podrobnosti odhadu uvádím pro možnost přepočtu. Platí $v\ge3/5, v<5/6, r/v<2/3, u/v<1/2$. Pro $R=r,v$ mají obyčejné derivace prvních dvou řádů mez 1 a třetí mez 2. Z Leibnizova pravidla vychází $|(R^L)^{(j)}|\le L^j R^{L-j}$ pro $j\le3$. Pro třetí řád je počítaný činitel nejvýše $L(L-1)(L-2)+3L(L-1)R+2LR^2\le L^3$.

Před násobením $P^2/b$ jsou chyby následující. Tabulka používá $m=v^L$, čárka značí obyčejnou derivaci v $u$.

| Člen po vydělení $2Lu v^L$ | Mez absolutní hodnoty | Mez absolutní hodnoty derivace |
|---|---:|---:|
| Příspěvek $r^L$ | $2L(2/3)^{L-2}$ | $7L^2(2/3)^{L-3}$ |
| Podélný příspěvek | $(L/2)(1/2)^{L-1}$ | $3L^2(1/2)^{L-2}$ |
| Náhrada $\log(1+T)$ výrazem $T=H_L-1$ | $52Lm$ | $310L^2m$ |

První mez v tabulce se získá z $((r^L)'+u(r^L)'')/(Lm)$. Druhá využije $Lu^{L-1}/[4m(1+u^L/2)^2]$. Pro třetí je čitatel před vydělením $2Lm$ roven $-T B/H_L-u(T')^2/H_L^2$, kde $B=T'+uT''$. Platí $|T^{(j)}|\le4(2L)^j m$, $|B|\le5L^2m, |B'|\le9L^3m, H_L>1/2$. To dává pro čitatel mez $104L^2m^2$ a pro jeho derivaci $411L^3m^2$ pomocí $2688m<1$. Dále $|m'/m|\le2L$. Po zahrnutí $P^2/b\le4$ a $|(P^2/b)'|\le3$ jsou obě meze pod $1500L^2(5/6)^{L-3}<1$. Hlavní člen má v $u=0$ znaménko $\sigma$ a velikost $2c>1$. V $u=1/4$ má znaménko $-\sigma$ a velikost $Lb/4-2c-1/16>1$. Jeho derivace má znaménko $-\sigma$ a absolutní hodnotu $Lb-2u>1$. V tomto rozsahu tedy leží právě jeden jednoduchý kořen.

Všechny zde použité číselné exponenciální meze klesají od $L=128$. Stačí ověřit jejich racionální hodnotu v tomto bodě a poměr sousedních délek. Na kladné ose je tudíž sled znamének pro sudá $L\ge4$ $+,-,+,-,+$, pro lichá $L\ge5$ $+,-,+,-$.

## 6. Celočíselná kontrola délky a intervalů

Koeficient neutrálního příčného souboru je
$$
 [y^j]C_L=\binom Lj\sum_{\substack{0\le k\le j\\2k-j=0\pmod 5}}\binom jk.
$$
Stejné koeficienty lze získat postupným přidáváním jednoho místa se třemi volbami $(0,0),(1,1),(-1,1)$, kde dvojice značí přírůstek zbytku modulo pět a přírůstek obsazení. Nezávislý přepočet použil tuto druhou konstrukci. Po vynásobení $V_L/3$ kladným $(1+2y)^2(1+2y^L)^2 C_L^2$ dostanu celočíselný polynom. Jeho vydělení $y$ kladné kořeny ani znaménka nemění. Pro daný interval $(a,b)$ se dosadí $y=(a+b x)/(1+x)$, vynásobí $(1+x)^{\deg}$ a spočtou změny znamének koeficientů. Descartesovo pravidlo dává horní mez počtu kořenů včetně násobností. Pro $y>1$ se nejprve obrátí koeficienty, čímž se přejde na $u=1/y\in(0,1)$. Znaménka na racionálních svědcích a na koncích pak dají stejnou dolní mez. Tím je rozhodnuta i jednoduchost všech nalezených kořenů. Pro $L=3$ se interval $(0,1)$ dělí v $1/2$ a oba podintervaly mají mez nula. Pro lichá $L=57,59,\ldots,127$ dává dělení osy $u$ v bodech $1/4,1/2,3/4$ po řadě meze $(1,0,0,0)$ a hodnoty v dělících bodech jsou nenulové.

## 7. Čtení Harmoniky

Příčný vztah má v každém místě volbu prázdna nebo dvou opačných šipek. Podmínka neutrality čte jejich součet v pětičetném okruhu. Pustí tedy i pět souhlasných šipek, které uzavřou celý oběh. Dva páry souhlasných hodnot filtru dávají v řídké škále závaží $2e^{-az}$ a $2e^{-bz}$ vedle stálého členu 1.

Při $y=z/L$ mají číselné hodnoty $0,a,b$ s těmito třemi normalizovanými váhami střední hodnotu $\mu$ a rozptyl $\sigma_a^2$. Na jednu příčnou orientaci pak připadá mezní obsazení $2z$ bez podmínky a $2z-z\mu$ s podmínkou. Součet jednotlivých rozptylů obsazení v neutrálním souboru má také mez $2z-z\mu$. Každé místo má totiž stejnou střední hodnotu $O(1/L)$, takže součet čtverců těchto hodnot jde k nule. Rozptyl celkového obsazení v neutrálním souboru je v limitě $2z-z\mu+z^2\sigma_a^2$. Celkový příspěvek souvislostí mezi různými místy je tedy $z^2\sigma_a^2>0$ a rozdíl obou rozptylů je $z\mu-z^2\sigma_a^2$ na orientaci. Dolní obrat nastává přesně v okamžiku, kdy tento společný příspěvek vyrovná úbytek místního rozptylu. U horního obratu soupeří příčný vztah s vlastními výkyvy celých podélných listů.

Výklad i důkazy se vztahují k pásu se třemi směry pevné délky jedna. Čtyřrozměrná mez, v níž rostou všechny čtyři směry, zůstává otevřená.

## 8. Kontrola úplnosti a opakování výpočtu

Pro $L\ge128$ mají sousední oblasti společné kraje, na nichž jsou odhady
ostré. Přehled uvádí počet kořenů uvnitř jednotlivých částí.

| Proměnná | Rozsah | Počet kořenů |
|---|---|---:|
| $z=Ly$ | $(0,3]$ | 1 |
| $y$ | $[3/L,1/4]$ | 0 |
| $y$ | $[1/4,3/4]$ | 1 |
| $y$ | $[3/4,1]$ | 0 |
| $u=1/y$ | $[19/40,1]$ | 0 |
| $u=1/y$ | $[1/4,19/40]$ | 1 pro sudé $L$, 0 pro liché $L$ |
| $u=1/y$ | $(0,1/4]$ | 1 |

Pro $1\le L\le127$ se zvlášť ověřují znaménka v bodech, které dělí
intervaly Descartesovy kontroly. Změny znamének dávají tolik různých
kořenů, kolik povoluje mez počítající násobnosti. Na kladné ose tím odpadají
i případné kořeny sudé násobnosti, při nichž by se znaménko nezměnilo.

Z kořene repozitáře lze spustit přesný výpočet v Pythonu 3.10 nebo novějším.

~~~
python3 notes/PHOTON-HOMOLOGY-VARIANCE-ROOTS/verify.py
~~~

Kód používá pouze standardní knihovnu. Kontroluje konečné délky, racionální
meze, 4 800 uzavřených intervalových obdélníků a číselné nerovnosti jednotných
odhadů. Úspěšný výpočet vypíše tři řádky začínající `PASS`. Jakýkoli nesoulad
počtu změn, nenulových znamének na hranicích, striktních intervalových nerovností
nebo mezí konstant výpočet zastaví.

Druhý přepočet sestavuje koeficienty po zbytcích modulo pět. Čitatel rozptylu skládá po dvojicích obsazení $i<j$ s vahou $c_i c_j(j-i)^2$. Počet kořenů ohraničuje znaménky Bernsteinových koeficientů a půlením de Casteljau. Podintervaly smí sčítat až po ověření, že dělicí bod má nenulovou hodnotu. Spouští se příkazem

~~~
python3 notes/PHOTON-HOMOLOGY-VARIANCE-ROOTS/audit_finite.py
~~~
