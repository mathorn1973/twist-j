# Šest skutečných H3 proudů určuje celý periodický Maxwellův tok

**NON-CANONICAL · L1 · přesná matematická konstrukce.** Příprava a lineární odečet se znaménky jsou dodané. Fyzikální výklad, nativní příprava a místní
identifikace energií zůstávají otevřené. Jde o navazující průzkumnou práci,
nikoli předregistrovanou veřejnou bránu nebo změnu Kánonu.

## 1. Nový výsledek a jeho rozsah

Na úplném nezměněném H3 toru **4×4** je sestrojen společný celočíselný
nosič se **64 slovy z O=Z[j] a jedním párovacím bitem**. Jeho šest
skutečných čtyřkruhů obsahuje celkem 24 potenciálně nenulových radiačních
slov. Dva nativní tiky realizují celý dvanáctirozměrný dynamický sektor
kroku T2 a nenulový úplný stav se vrací po deseti ticích.

Z šesti skutečných **skalárních energetických proudů Q za tento oběh**
lze pevným racionálním lineárním odečtem přesně sestavit všech šedesát
položek Maxwellova integrovaného incidenčního toku. To platí jako
kvadratická identita na celém nosiči. U obou původních celočíselných
svědků jsou přepraveny jejich celé dráhy i jejich celé integrované toky.

Převod se týká toku **za celý oběh**. Jednotlivé místní energie a jejich
změny po každém dvoutiku nejsou přepraveny tímto odečtem. Konkrétní
překážka je uvedena v oddílu 9.

## 2. Co již bylo ve zdrojích

[PR #2352, PROOF-REFERENCE](https://github.com/mathorn1973/twist-j/blob/1317209e2fa3a8165513d9910f866e9348dc09e6/probes/P-H3-REFERENCE-CIRCULATION-2/PROOF-REFERENCE.md)
již dokazuje celé působení dvou přijatých párování na antiperiodickém
profilu (u,v,−u,−v), u≡v mod2. Dvě párování jej mění na
(rho u,rho v,−rho u,−rho v). Tento mechanismus zde není vydáván za nový.
Stejná práce zkoumá relativní fázi, aktivní B a změny směru proudu.

[PR #2364, PROOF-NATIVE](https://github.com/mathorn1973/twist-j/blob/f0c81632bda48a40c921c9702d57bca8fb51dbb7/probes/P-H3-ACQUIRED-CONTROL-PHASE-1/PROOF-NATIVE.md)
dodává jiný skutečný nativní most: získaný radiační odkaz řídí dvě
nezávislé materiálové fáze. Jeho operace trvá 90 tiků a úplná perioda
450; integrované proudy na jeho svazcích jsou nulové. Není použit jako
náhrada desetitikového proudového nosiče.

Novým doplněním této poznámky je **úplná lineární mapa mezi šesti
skutečnými H3 proudy a celým šedesátipoložkovým tokem modelu #2346**,
spolu se společným kódováním všech celočíselných dynamických příprav,
úplným účtem a přesným vymezením rozdílu mezi oběhovým a krokovým tokem.

Přečtené revize:

| Zdroj | Commit |
| --- | --- |
| #2346: matice D2,D3 a model středového kroku | `464e7af7142d40ced87e09fb61d5cb88d148f8a2` |
| #2352: antiperiodické proudící profily | `1317209e2fa3a8165513d9910f866e9348dc09e6` |
| #2360: nezměněný H3, úplné stavy a účty | `62d2bd4c75e0f9d89b1c874c96fd101e944181b7` |
| #2364: získaný odkaz a nezávislé fáze | `f0c81632bda48a40c921c9702d57bca8fb51dbb7` |

## 3. Přesný proud jediného kontaktu

Pišme rho=j² a q(z)=Tr(z bar(z))/2. U vstupních slov x,y označme
s=x+y a d=x−y. Je-li d v 2O, kontakt dává

\[
 x'=(s+\rho d)/2,\qquad y'=(s-\rho d)/2.
\]

Přenos do druhého konce je

\[
 \Delta q_y=\frac14\operatorname{Tr}
       \bigl((1-\bar\rho)s\bar d\bigr).
\]

Vzorec vyplývá přímým roznásobením h(y')−h(y). Ukazuje, jak do
skutečného místního proudu vstupuje vzájemná fáze součtu a rozdílu.
U odmítnutého kontaktu je přenos nula, protože se nepohne žádné slovo.

Pro dva libovolné celočíselné parametry a,b v O použijeme profil

\[
 (a+b,\ a-b,\ -a-b,\ -a+b).
\]

První párování mění (a,b) na (a,rho b), druhé na (rho a,rho b).
Rozdíly právě párovaných slov jsou dvojnásobky b, respektive a,
takže všechny C kontakty v této rodině přijímají pro všechny amplitudy
a po všechny časy. Úplný účet jednoho kruhu je

\[
 H_{\rm kruh}=4(h(a)+h(b)),\qquad
 Q_{\rm kruh}=4(q(a)+q(b)),\qquad R_{\rm kruh}=0.
\]

Každý ze čtyř kladně orientovaných svazků kruhu má za deset tiků
tentýž přenos

\[
 \mathcal J(a,b)=5\operatorname{Tr}
       \bigl((1-\bar\rho)a\bar b\bigr).
\]

Obě amplitudy se účastní skutečného kontaktu a jejich vzájemná fáze
mění jeho proud. Jde o působení na celé rodině O², ne pouze o seznam
pěti připravených hodnot.

## 4. Šest proudových kanálů na jediném úplném poli

Vezměme tři nezávislé amplitudy g0,g1,g2 v O. Pro každý pár i<j
postavme dva předchozí kruhy:

\[
 (a,b)=(Jg_i,g_j),\qquad (a,b)=(-jg_i,g_j),\qquad J=1+\rho.
\]

Definujme dvě imaginární veličiny

\[
 \delta_1=\rho-\rho^{-1}=j^2-j^3,\qquad
 \delta_2=\rho^2-\rho^{-2}=j^4-j.
\]

Přesné identity

\[
 (1-\bar\rho)J=\delta_1,\qquad
 (1-\bar\rho)(-j)=\delta_2
\]

dávají přímo skutečné nativní proudy

\[
 \mathcal J_{ij,m}=5S_{ij,m},\qquad
 S_{ij,m}=\operatorname{Tr}(\delta_m g_i\bar g_j).
\]

Není třeba rozdílový odečet dvou pomocných kruhů ani neceločíselná
příprava. Pořadí šesti kanálů je
(01,1),(01,2),(02,1),(02,2),(12,1),(12,2).

Jejich úplné osazení:

| Kanál | Dvojice amplitud | Dráha | Celý kruh |
| --- | --- | --- | --- |
| 0 | Jg0, g1 | CORR | řádek y=0, x=0,1,2,3 |
| 1 | −jg0, g1 | CORR | řádek y=1 |
| 2 | Jg0, g2 | CORR | řádek y=2 |
| 3 | −jg0, g2 | CORR | řádek y=3 |
| 4 | Jg1, g2 | CLK | sloupec x=0, y=0,1,2,3 |
| 5 | −jg1, g2 | CLK | sloupec x=1 |

Každý kruh obsahuje v uvedeném pořadí čtyři slova
(a+b,a−b,−a−b,−a+b). Ostatní CLK sloupce a všechny materiálové
souřadnice jsou nulové. Nulové souřadnice jsou součástí úplného stavu.
Počáteční párovací bit je nula.

V průsečíku CLK a CORR nevzniká skrytá interakce: materiálový rozdíl
je stále nula a původní místní kontakt B zůstává identitou. Větev B1 jej
vyžaduje nenulový; větev B2 s nenulovým f by vyžadovala 0=h(J)h(f).
Případné odmítnutí paritní podmínky B dává rovněž identitu. Tato
konstrukce B nepřepisuje a nevypíná.

Celý H3 krok obsahuje 32 C kontaktů a 16 volání B. V této rodině
všechny C přijmou a všechny značky B jsou B0. Po dvou ticích je celé
pole znovu ve stejném připraveném tvaru s g→rho g a s bitem nula.
Nenulový úplný stav má nejmenší periodu deset tiků; nulové pole s bitem
periodu dva.

## 5. Přesná mapa na Maxwellův integrovaný tok

Nechť T=T2 a D je přesná matice D2 z #2346. Vektor x=(e,b) má šest
elektrických a deset magnetických souřadnic. Dynamický nosič je
W={x:D3ᵀb=0}. Matice

\[
 P=[4T^{3k}e_i]_{i=0,1,2;\ k=0,1,2,3}
\]

má celočíselné položky, hodnost 12 a obraz W. Splňuje

\[
 TP=P\operatorname{diag}(M_\rho,M_\rho,M_\rho).
\]

Tedy obě nativní aktualizace převedou celý zakódovaný Maxwellův stav
jedním krokem T, včetně všech jeho souřadnic.

Pro původní normalizaci energie E=||x||²/2 a h=2 je přenos za jeden
modelový krok

\[
 I_n(i,j)=2D_{ij}\bar e_i\bar b_j,
 \quad \bar e=(e_n+e_{n+1})/2,
 \quad \bar b=(b_n+b_{n+1})/2.
\]

Integrovaný přenos je F(x)=Σ(n=0..4) I_n. Byla sestrojena a na všech
kvadratických koeficientech ověřena celočíselná matice N velikosti
60×6, pro niž

\[
 \boxed{F(Pg)=\frac15N S(g)=\frac1{25}N\mathcal J(g).}
\]

Matice F je zde při násobení rozvinuta po řádcích. **Celá N** je
součástí strojově čitelného očekávaného výstupu
`current_bridge_results.json`, pod klíčem `flow_integer_reader_N`.
Pro šest nezávislých souřadnic (F00,F01,F02,F03,F12,F15) má příslušná
čtvercová část N tvar

\[
 \begin{pmatrix}
 -8&-6&3&1&3&1\\
 7&4&3&1&-4&-3\\
 -3&-1&8&6&-3&-1\\
 7&4&-7&-4&0&0\\
 3&1&-4&-3&7&4\\
 -7&-4&0&0&7&4
 \end{pmatrix}.
\]

Je nesingulární. Žádný ze šesti tokových stupňů není vypuštěn.

Označme L=(P[0:12,:])⁻¹[I12,0]. Celá matice **4L je celočíselná**,
což kontrola přepočítá z původního D. Pro každé celočíselné x v W lze
proto uložit skutečná celočíselná slova

\[
 g=4Lx,\qquad x=Pg/4.
\]

Tato společná příprava zahrnuje všechny celočíselné periodické
trajektorie. Příslušný pevný odečet z nativních proudů je

\[
 \boxed{F(x)=\frac1{400}N\mathcal J(g).}
\]

Číslo 400 není přizpůsobeno jedinému svědkovi: vzniká z faktoru 25 předchozí identity
a z kvadratického měřítka 4². Příprava, matice P i odečet N jsou
záměrně sestrojeny podle zadaného modelu a nejsou vydávány za jeho
fyzikální výběr.

## 6. Úplná cena

Pišme phi=−j²−j³ a Theta=h(J)=2−phi. Protože h(−j)=1, po sečtení
všech šesti kruhů vychází

\[
 M=R=0,\qquad
 H=8(3-\phi)h(g_0)+4(5-\phi)h(g_1)+16h(g_2),
\]

\[
 Q=8q(Jg_0)+8q(g_0)+4q(Jg_1)+12q(g_1)+16q(g_2).
\]

Žádná kopie amplitudy není zadarmo: každé její skutečné slovo je
v tomto součtu počítáno. Následující hodnoty patří společnému zařízení
pro celý dvanáctirozměrný nosič, nikoli nejlevnějšímu přístroji pro jediný vstup.

| Příprava | Maxwell E | Nativní g ve čtyřkoeficientovém zápisu | Nativní H | Nativní Q |
| --- | ---: | --- | --- | ---: |
| Původní svědek | 12 | (2,0,0,0); (−2,−4,−4,0); (0,0,0,0) | 272+176phi | 720 |
| Minimální svědek w | 4 | (0,2,2,0); (0,−2,0,0); (0,0,2,0) | 208+16phi | 432 |

Tento proudový převod není předchozí energeticky metrický převod B.
Poměry Q/E jsou zde 60 a 108, takže E nelze na celém novém zařízení
ztotožnit s jediným násobkem úplného nativního účtu Q.

## 7. Konkrétní přepočtené výsledky

Pro původní přípravu

\[
 e=(2,0,0,0,0,0),\quad
 b=(0,0,2,0,2,2,2,2,0,0)
\]

jsou skutečné nativní proudy na prvním kladném svazku každého kruhu

\[
 \mathcal J=(-200,200,0,0,0,0).
\]

Na všech zbývajících třech svazcích téhož kruhu jsou stejné. Každý
jiný orientovaný svazek úplného pole má nulový integrovaný proud.
Pevný odečet dává přesně první řádek

\[
 (1,-3/2,1,-3/2,1,0,0,0,0,0)
\]

a všech dalších padesát položek. Oba součty, po řádcích i po sloupcích,
jsou nula.

Pro w=(-1,0,−1,0,1,−1; −1,0,0,−1,−1,1,0,0,0,0) vycházejí

\[
 \mathcal J=(0,-100,0,-100,0,100),
\]

a první řádek rekonstruovaného F je

\[
 (3/2,-2,-3/2,0,2,0,0,0,0,0).
\]

Vzájemná fáze opravdu působí uvnitř nativních kontaktů. Například
g=(1,1,1) a g=(1,rho,1) mají shodné úplné nativní účty
H=60−12phi, Q=108, M=R=0. Jejich skutečné proudové šestice jsou
však (0,0,0,0,0,0) a (25,0,0,0,−25,0). Rovnost těchto nativních
účtů není tvrzením o rovnosti příslušných Maxwellových energií.

Obecně komplexní sdružení všech g zachová každé h(g) i h(Jg),
tedy úplný nativní účet. Protože bar(delta_m)=−delta_m, obrátí
všech šest proudů. U elektrického kódování P komplexní sdružení
odpovídá časovému obrácení (e,b)→(e,−b), které zachovává i Maxwellovu
energii. Tato obecná symetrie poskytuje celé rodiny stejně energetických
příprav s opačným oběhovým tokem.

## 8. V jaké třídě je šest kruhů minimum

Jeden samostatný kruh dává po úplném návratu jediný skalární proud:
kontinuita ztotožní jeho čtyři hodnoty. Obraz Maxwellových periodických
toků má šest racionálních rozměrů. V třídě nezávislých čtyřkruhů,
z nichž každý dodává jeden skalární Q proud pevnému lineárnímu odečtu,
je proto potřeba alespoň šest kruhů. Zde je šest dosaženo.

Hostitel 4×4 je nejmenší torus pro uvedené osazení celých čtyřkruhů
podél os: 4×2 a 2×4 pojmou v tomto uspořádání pouze dva. Není tvrzena
nejmenší cena mezi všemi H3 aparáty s aktivním B, odmítanými kontakty
nebo jiným časovým průběhem.

Při jiném odečtu lze ušetřit: úplný Hermitovský proud jednoho prvního
typu kruhu je

\[
 \mathcal H_{ij}=5\delta_1(g_i\bar g_j-\bar g_i g_j)\in\mathbb Z[\phi].
\]

Má dvě racionální souřadnice. Tři takové H proudy proto určují šest
tokových stupňů; z druhé souřadnice lze získat
Tr((rho+bar(rho)) H_ij)/2. To je jiná, úplnější četba zachovaného
Hermitovského účtu. Hlavní šestikruhová konstrukce používá výhradně
šest skutečných skalárních Q proudů.

## 9. Přesná zbývající mez

Po každých dvou skutečných ticích je každé obsazené H3 slovo
vynásobeno rho. Každé místní h i q se tedy na všech sudých řezech
vrací na tutéž hodnotu. Nativní kontaktní proudy mají stále stejný
dvoutikový vzor.

Modelové souřadnicové energie se naproti tomu mění v pěti krocích.
U původního svědka například první elektrická souřadnice přejde
z 2 na 0, tedy její energie z 2 na 0. Takový krokový přenos nelze
v tomto zařízení připsat pevnému místnímu součtu skutečných nativních
q, které se po dvoutiku nezměnily. Stejnou překážku nezruší přidání
dalších oddělených kruhů této rodiny.

Přesný výsledek proto zní: **nativní H3 uskutečňuje celý dodaný
periodický pohyb a jeho skutečné oběhové proudy nesou dost údajů
k přesné rekonstrukci celého Maxwellova integrovaného toku**.
Zbývá sestrojit jeho místní krokovou energetiku, nativní přípravu
a čtení, prostorové přiřazení a fyzikální výběr. Topologie
Poincarého prostoru, odečet N ani h=2 nejsou touto konstrukcí vybrány
nezávisle na cíli.

## 10. Co přesně ověřuje kód

`verify_current_bridge.py` a `exact_model.py` používají jen standardní
knihovnu a přesnou celočíselnou nebo racionální aritmetiku. Výpočet:

- Odvodí T a P z původního D, ověří hodnost, vazby a celočíselné kódování 4L.
- Sestrojí N a ověří **všech 78 koeficientů kvadratických forem** v každé
  z jeho šedesáti výstupních souřadnic. Dvanáct nosných vektorů a jejich
  66 dvojitých součtů určuje všechny koeficienty; nejde o domněnku z výběru dat.
- Na těchto 78 přípravách navíc provede **780 skutečných H3 tiků** a
  porovná odečet z jejich skutečných kontaktních proudů s cílovým F.
- V každém tiku zahrne všech 64 slov, post-C i post-B řez, párovací bit,
  všech 32 kontaktů, jejich H a Q proudy, 16 B větví, úplné účty a inverzi.
- Samostatně zkontroluje oba svědky, nulový vstup, relativní fázi a
  rozpor krokových místních energií. Kontroly zůstávají stejné při
  stručném i úplném výstupu.

Samostatně napsaná pětikoeficientová implementace H3 poté ověřila
oba svědky, každý na všech deseti úplných ticích a všech C/B řezech.
U původního E12 souhlasily H=272+176phi, Q=720 a proudy
(−200,200,0,0,0,0); u minimálního E4 souhlasily H=208+16phi, Q=432
a proudy (0,−100,0,−100,0,100). V obou případech souhlasily přesná
inverze, místní kontinuita a nejmenší úplná perioda deset. Tato
implementace před vlastním během nečetla primární výsledek v kódu.
Je to kontrola v téže pracovní relaci, nikoli vnější vědecká oponentura.

Spuštění s kompaktním očekávaným výstupem:

```sh
python3 -B verify_current_bridge.py
```

Úplné řezy obou svědků lze znovu získat:

```sh
python3 -B verify_current_bridge.py --full
```

Kompaktní výstup obsahuje celou N, celé kódování, svědky, jejich proudy,
účty a deterministické otisky úplných průběhů. Uložení pouze otisků
nezkracuje provedené kontroly. Nebyl proveden fyzikální pokus, nová
veřejná předregistrovaná brána ani změna Kánonu.
