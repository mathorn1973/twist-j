# Věta: pozitivní místní energie nelze vložit do přijatého lineárního dvoutikového H3

**NON-CANONICAL.** Dokázané tvrzení o přesně vymezené matematické třídě.
Nejde o zákaz obecné nativní realizace, nelineárního zařízení, jiného
časového bloku ani fyzikální interpretace.

**Zdroj nativního zákona:** [veřejný základ v119](https://github.com/mathorn1973/twist-j/blob/aec3b579fe6ec3c77d44a555bc2f773017ded43f/canon/CANON.md),
oddíl „Native law, full accounts and a funded long-wave sector“.
**Zdroj modelu:** [PR #2346](https://github.com/mathorn1973/twist-j/tree/464e7af7142d40ced87e09fb61d5cb88d148f8a2/probes/P-INTEGER-POINCARE-2),
s časovým krokem `h=2` a nezávisle ověřeným dynamickým minimálním
mnohočlenem `Phi5`.

## 1. Přesná třída

Položme `K=Q(j)`, `j^4+j^3+j²+j+1=0`, `rho=j²`,
`phi=−j²−j³`. Konjugace znamená `bar(j)=j^4`. Nativní účet slova je

\[
 q(u)=\tfrac12\operatorname{Tr}_{K/\mathbb Q}(u\bar u).
\]

V bázi `(1,j,j²,j³)` má matice `2q` tvar
`G=5I4−11^T`; má vlastní čísla `1,5,5,5`, a proto je kladně definitní.

Zdroj je racionální prostor `V` dimenze dvanáct s lineárním krokem `T`,
jehož minimální mnohočlen je `Phi5`. Může to být právě omezený nosič
Maxwellova modelu. Je dána `T`-invariantní celočíselná mříž `Lambda`
plné hodnosti v `V`. Modelová místní energie je
`E_ell(x)=ell(x)²/2` pro libovolný nenulový racionální lineární
funkcionál `ell`; všech šestnáct modelových souřadnic je takovým případem.

Připusťme libovolný konečný sudý H3 torus a libovolný konečný počet jeho
označených slov. Na každé zkoumané úplné přípravě a na všech jejích
dosažených meziřezech předpokládejme:

- každý transportní kontakt `C` přijme paritní podmínku;
- každá skutečná akce `B` je identitou, podle původního zákona;
- porovnáváme dva úplné tiky, tedy návrat stejného párovacího bitu.

Nulové hmotové souřadnice jsou dostatečným, nikoli nutným případem druhé
podmínky. Povoleny jsou také nenulové hmotové přípravy, pokud jejich
skutečné kontakty `B` zůstávají identitou na celé dosažené rodině.

Příprava má podobu `Enc(x)=Lx+c`, kde `L:V->K^N` je racionální lineární,
`c∈K^N` je libovolný pevný úplně započtený přípravný základ a párovací bit
je pevný. Kódování je časově pevné a platí úplná stavová rovnost

\[
 F^2\operatorname{Enc}(x)=\operatorname{Enc}(Tx)
 \qquad\text{pro každé }x\in\Lambda.
\]

Samotná příprava má samozřejmě nabývat celých nativních stavů na
`Lambda`. V důkazu povolíme její racionální rozšíření; tím se třída
zvětší a záporný výsledek se nezoslabí.

Místní energetické čtení smí používat libovolný konečný pozitivní výběr
skutečných slovních účtů a odečíst jejich pevné přípravné účty:

\[
 E_\ell(x)=\sum_s\lambda_s
       \bigl[q(L_sx+c_s)-q(c_s)\bigr],
 \qquad\lambda_s\ge0,
\]

kde `L_s,c_s` jsou skutečné souřadnice úplné přípravy. Váhy a výběr slov
jsou pevné. Překrývání výběrů mezi cílovými uzly není zakázáno. Nesmí se
měnit znaménko kvadratické energie zápornou vahou.

## 2. Tvrzení

**V uvedené třídě neexistuje taková pozitivní identifikace ani jedné
nenulové modelové energie `ell²/2`. Zejména neexistuje současná pozitivní
místní identifikace všech šestnácti souřadnicových energií.**

Tvrzení platí pro všechny konečné sudé rozměry toru a pro celou mříž
`Lambda`. Není založeno na prohledání konečného souboru velikostí ani na
několika vstupních stavech.

## 3. Dvoutikový transportní symbol

Při přijaté paritě je kontakt na dvou slovech lineární nad `K`:

\[
 (a,b)\longmapsto(\alpha a+\beta b,\beta a+\alpha b),
 \qquad\alpha=(1+\rho)/2,\quad\beta=(1-\rho)/2.
\]

Protože `B` na celé rodině nemění žádné slovo, jsou čtyři koleje skutečně
nezávislé: `r0,r2,CLK` se párují svisle a `CORR` vodorovně. Celý
dvoutikový operátor je přímým součtem stejných jednoosých operátorů.
Stačí proto jedna osa délky `2n`.

Rozdělme osu do buněk `(a_m,b_m)` pro místa `(2m,2m+1)`, `m mod n`.
První párování působí uvnitř buňky maticí

\[
 E=\begin{pmatrix}\alpha&\beta\\\beta&\alpha\end{pmatrix}.
\]

Druhé párování spojuje `b_m` s `a_(m+1)`. Pro Fourierův mód
`(a_m,b_m)=z^m(a,b)`, `z^n=1`, má tedy matici

\[
 O(z)=\begin{pmatrix}\alpha&\beta z^{-1}\\
                         \beta z&\alpha\end{pmatrix}.
\]

Použité pořadí dává `M(z)=O(z)E`, tj.

\[
 M(z)=\begin{pmatrix}
  \alpha^2+\beta^2z^{-1}&\alpha\beta(1+z^{-1})\\
  \alpha\beta(1+z)&\alpha^2+\beta^2z
 \end{pmatrix}.
\]

Přímo `alpha²−beta²=rho`, a tudíž

\[
 \det M(z)=\rho^2,\qquad
 \operatorname{tr}M(z)=2\alpha^2+\beta^2(z+z^{-1}).
\]

Diskrétní Fourierova změna báze je invertibilní nad rozšířením
obsahujícím `K` a `n`-té kořeny jednotky. Tím vyčerpá celý konečný
jednoosý operátor, nikoli pouze vybrané módy. Osa délky dva odpovídá
`n=1,z=1` a je zahrnuta beze změny. Začátek s opačným párovacím bitem
pouze zamění pořadí dvou invertibilních činitelů a má shodné spektrum.

## 4. Úplná klasifikace pátých kořenů v nativním symbolu

Pro `lambda=rho^a` je charakteristická rovnice ekvivalentní

\[
 z+z^{-1}
 =\frac{\rho^a+\rho^{2-a}-2\alpha^2}{\beta^2}.
\]

Jmenovatel je nenulový, protože `rho≠1`. Přesná redukce v `K` dává:

| `a` | Pravá strana | Důsledek |
|---|---:|---|
| 0 | `2` | `z=1` |
| 1 | `−2` | `z=−1`; možné jen pro sudé `n` |
| 2 | `2` | `z=1` |
| 3 | `6+4j²+4j³=6−4phi` | nemožné |
| 4 | `6+4j²+4j³=6−4phi` | nemožné |

Hodnota `u=6−4phi` splňuje

\[
 u^2-8u-4=0,
\]

její dva racionální algebraické sdružence jsou `4−2sqrt(5)` a
`4+2sqrt(5)`. Druhý je větší než dvě.

Nyní předpokládejme pro spor `u=z+z^-1` s kořenem jednotky `z`.
Každé vložení pole `Q(u)` do `C` se prodlouží do cyklotomického pole
`Q(z)`. Obraz `z` je stále kořenem jednotky, konkrétně jeho vhodnou
mocninou. Obraz `u` proto vždy leží v `[-2,2]`, neboť je součtem
komplexně sdružených čísel na jednotkové kružnici. To odporuje sdruženci
`4+2sqrt(5)>2`.

Tento argument **neponechává `z` při změně vložení uměle pevné**.
Vložení se prodlužuje na celý potřebný obor a může měnit i `z`; jeho
obraz však zůstává kořenem jednotky a potřebná mez stále platí.

Proto na žádném konečném sudém toru nejsou vlastními čísly úplného
přijatého dvoutikového operátoru `M` hodnoty `rho³` a `rho⁴`. Jeho
povolené primitivní páté fáze jsou nanejvýš `rho,rho²`. Fáze `1` je
nehybná a není primitivní.

Zde jde o spektrum původního operátoru **nad K** při pevných koeficientech
nativního zákona. Jeho přepis do racionálních koeficientů samozřejmě
obsahuje i všechny Galoisovy sdružence. Tento důkaz netvrdí opak a není
ve sporu s existencí racionálního nosiče s mnohočlenem Phi5. Rozhodující
je až rovnice jednotlivých větví kodéru pro tentýž K-lineární operátor
M v oddílu 6.

## 5. Od celé invariantní mříže k racionální proplétající mapě

Označme `M` právě popsaný úplný lineární transport na všech slovech.
Na každé přípravě a jejím jednotikovém meziřezu se podle předpokladu
skutečná nativní evoluce rovná tomuto lineárnímu výrazu. Proto

\[
 M(Lx+c)=LTx+c\qquad(x\in\Lambda).
\]

Dosazením `x=0` dostaneme `Mc=c`. Odečtením této rovnosti plyne
`MLx=LTx` na celé `Lambda`. Jelikož `Lambda` má plnou hodnost a obě
strany jsou racionální lineární mapy, rovnost se rozšíří na celé `V`:

\[
 ML=LT.
\]

Stejně se každá zkoumaná kvadratická energetická rovnost na `Lambda`
rozšíří jako polynomická identita na `V`. Například stačí vyhodnocení
na celočíselných násobcích mřížové báze a jejich součtech; z nich se
jednoznačně určí všechny konstantní, lineární a kvadratické koeficienty.
Žádná vlastnost výjimečně vybraných vstupů se zde nevydává za vlastnost
celého nosiče.

## 6. Dvě povolené nativní fáze znamenají dvě Galoisovy větve kodéru

Protože minimální mnohočlen `T` je ireducibilní `Phi5`, lze `V` vybavit
strukturou `K`-vektorového prostoru tak, že násobení `rho` znamená `T`.
Jeho dimenze nad `K` je tři. Tato identifikace pouze volí algebraické
souřadnice důkazu; nemění nativní slova ani pravidlo evoluce.

Nechť `sigma_a(j)=j^a`, `a=1,2,3,4`. Každá racionální lineární mapa
`L:K³->K^N` má jednoznačný rozklad

\[
 L(g)=\sum_{a=1}^4 A_a\sigma_a(g),\qquad A_a\in M_{N\times3}(K),
\]

kde automorfismus působí po souřadnicích. Nezávislost automorfismů lze
dokázat přímo: vezměme nejkratší netriviální relaci mezi nimi a dva
různé automorfismy v ní. Existuje prvek `a`, na němž se liší. Odečtení
relace vyhodnocené v `ag` a příslušného násobku relace v `g` jeden člen
zruší a alespoň jeden ponechá nenulový. Vznikne kratší relace, spor.
Jednočlenná relace není možná, protože automorfismus je nenulový.
Čtyři koeficienty v `K` dávají přesně šestnáct racionálních parametrů,
což je dimenze všech map `K->K`; nezávislé automorfismy tedy tvoří úplnou
bázi. Tentýž rozklad se použije na každý vstupní a výstupní blok.

Dosadíme jej do `ML=LT` a použijeme `Tg=rho g`:

\[
 \sum_a MA_a\sigma_a(g)
 =\sum_a \rho^a A_a\sigma_a(g).
\]

Nezávislost automorfismů dává pro každé `a` zvlášť

\[
 (M-\rho^a I)A_a=0.
\]

Podle oddílu 4 jsou `M−rho³I` a `M−rho⁴I` invertibilní. Proto
`A3=A4=0`. Každé skutečné označené slovo má tedy lineární část tvaru

\[
 L_s(g)=\sum_i a_{si}g_i+\sum_i b_{si}\sigma_2(g_i).
\]

Pevný přípravný základ `c` může být nenulový ve statickém vlastním
prostoru. Nemůže vrátit chybějící homogenní větve kodéru.

## 7. Nenulová hodnost jedna vyžaduje všechny čtyři větve

Nechť `H:K³->K` má racionální hodnost jedna a není nulová. Existuje
`v∈K`, `v≠0`, a nenulový racionální funkcionál `ell`, že `H=v ell`.
Stopová forma je nesingulární přímo: pro nenulové `d` lze dosadit
`g=d^-1` a dostat `Tr(dg)=Tr(1)=4`, takže nenulové `d` nedává nulový
funkcionál. Shoda dimenzí čtyři proto dává jednoznačné vyjádření každého
racionálního funkcionálu stopou. Existují tedy jediné `d_i∈K` s

\[
 \ell(g)=\sum_i\operatorname{Tr}_{K/\mathbb Q}(d_i g_i).
\]

Rozvinutím stopy podle čtyř automorfismů získáme

\[
 H(g)=\sum_a\sum_i v\sigma_a(d_i)\sigma_a(g_i).
\]

Pro alespoň jedno `i` je `d_i≠0`, a pro takové `i` jsou všechny čtyři
koeficienty `v sigma_a(d_i)` nenulové. Jde o pole a automorfismy nenulový
prvek nenulují. Díky jednoznačnosti rozkladu se tyto větve nemohou
skrýt či zrušit jiným zápisem.

Každá nenulová hodnost jedna proto vyžaduje všechny čtyři větve.
Žádná nenulová slovní mapa z oddílu 6 nemůže mít hodnost jedna.

## 8. Pozitivita dokončuje spor, i po odečtení pevných přípravných energií

Předpokládaná místní energetická rovnost má homogenní kvadratickou část

\[
 \frac{\ell(x)^2}{2}=\sum_s\lambda_s q(L_sx).
\]

Pro `x∈ker ell` je každá nenulově vážená pravá strana nezáporná a jejich
součet nulový. Kladná definitnost `q` proto nutí
`ker ell⊂ker L_s` pro všechna `s` s `lambda_s>0`. Každé takové `L_s`
faktorizuje přes jednorozměrný podíl a má racionální hodnost nejvýše jedna.

Podle oddílu 7 však nenulovou hodnost jedna mít nemůže. Všechny kladně
vážené `L_s` tedy musejí být nulové, takže i levá strana je identicky
nulová. To odporuje `ell≠0`. Věta je dokázána.

Konstantní přípravný základ ani vzájemné rušení jeho lineárních
polarizačních členů tento krok neovlivní. Odečtení `q(c_s)` bylo od
počátku výslovně dovoleno.

## 9. Přesné meze závěru

Věta vylučuje celou uvedenou pozitivní, časově pevnou, afinně kódovanou
dvoutikovou třídu s přijatými transporty a identickými `B` akcemi. Není
to jen kritika již nalezených nezávislých opačných dvojic ani jen
dvourozměrného toru.

Nevylučuje správně započtené přípravy s datově závislým odmítáním `C`,
aktivními kontakty `B`, nelineárním kódem nebo nativním nelineárním
přístrojem, jiným časovým blokem, případně časově měněným čtením. Takový
návrh ovšem musí uvést, který předpoklad mění, a znovu dokázat úplné
stavové i místní energetické rovnosti.

Čtení se znaménky skutečných integrovaných proudů z šesti fázově citlivých
kanálů je s větou slučitelné: nepředstavuje pozitivní rozklad šestnácti
jednotlivých modelových energií do skutečných místních účtů. Proto může
přesně reprodukovat integrovaný tok, aniž dodává místní energetické vložení.

## 10. Samostatná kontrola

```bash
python3 verify_local_energy_obstruction.py
```

Ověřovač používá pouze standardní knihovnu Pythonu. Kontroluje celé
Laurentovy identity symbolu, všech pět hodnot `lambda`, přesný mnohočlen
zakázané hodnoty, úplnou šestnáctirozměrnou bázi semilineárních operátorů,
nesingulární stopovou formu a všechny bilineární koeficienty rozkladu
hodnosti jedna. Navíc nezávisle kontroluje všech třicet šest kvadratických
koeficientů dvoutikové proudové polarizace. Věta pro všechny velikosti
toru používá důkaz výše, nikoli konečné prohledávání.
