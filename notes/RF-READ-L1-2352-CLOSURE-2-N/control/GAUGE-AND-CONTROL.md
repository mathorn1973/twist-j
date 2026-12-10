# Co nové řadiče umějí a co z jejich materiálové paměti nemohou číst

**NON-CANONICAL · L1 · pracovní podklad pro v120.**

## Výsledek přezkumu

Nativní střídání v #2366 skutečně překonává dřívější zachování řídicího
bitu. Jeho volba dalšího kroku však zůstává nezávislá na obou materiálových
fázích. Samotné připojení radiačních referencí tuto hranici neodstraní.
Je nutná relativní materiálová fáze ve stejném sloupci nebo jiný kód,
který uvedenou souměrnost nechrání.

Souměrnost sama již stojí v
[důkazu #2366](https://github.com/mathorn1973/twist-j/blob/39cad26fa56e1064387db56b2d17652b55c851df/probes/P-H3-AUTONOMOUS-CONTROL-HANDOFF-1/PROOF-NATIVE.md),
v oddílu „Six cuts and the two material rotors“, od odstavce začínajícího
„More generally multiplication“. Níže se nepředkládá jako nový objev.
Novým použitím je přesný důsledek pro čtení a připojení fázového archivu,
včetně libovolně dlouhého běhu a libovolného aparátu, který tuto souměrnost
počátečních stavů zachová.

Současně byl sestrojen a nezávisle přepočten **skutečný nativní únik z této
hranice**: připravený přístroj s účtem 34 převádí relativní materiálovou fázi
do sousedního radiačního slova během dvou kroků F a sám se vrací po 30
krocích. Rozšíření s účtem 48 použije tento získaný záznam ke skutečnému
dalšímu rozhodnutí nezávislého materiálového rotoru. Jeho úplný návrat však
dosavadní rotorový zápis zruší. Konstrukce a přesné meze jsou v
`NATIVE-PHASE-READER.md`.

## 1. Připnuté zdroje a jejich rozhraní

| Zdroj | Připnutá revize | Dokázané připravené rozhraní | Hranice pro skládání |
|---|---|---|---|
| #2360 | `62d2bd4c75e0f9d89b1c874c96fd101e944181b7` | Dva skutečné zápisy; samostatný SELECT | WRITE nemění načtený program při návratu; SELECT si drží řídicí bit |
| #2362 | `0175e45471ca7825bb8cc9cd37c8f0620f878cba` | \(F^9E(b,s)=E(b,1-s)\) | Přenáší původní bit; sloupcové součty nedovolí jeho přepsání |
| #2364 | `f0c81632bda48a40c921c9702d57bca8fb51dbb7` | \(F^{90}E(b,k,l)=E(b,k+2b,l+2(1-b))\) | Řídicí bit je pevný; radiační průběh nečte k ani l |
| #2366 | `39cad26fa56e1064387db56b2d17652b55c851df` | \(G(0,k,l)=(1,k+4,l+4)\), \(G(1,k,l)=(0,k+2,l)\), \(G=F^3\) | Bit se skutečně střídá, ale střídání nezávisí na k ani l |

Všechny zdejší kopie mají ověřený Git blob proti odpovědi konektoru.
`source/manifest.json` váže cestu, revizi a blob. `RESULTS.json` přidává
SHA-256 skutečně čtených bajtů. Zdrojové programy nebyly použity jako
výpočetní jádro této oponentury.

## 2. Sloupcová fázová souměrnost celého H3

Na obecném sudém toru \(n_x\times n_y\) zvolme pro každý sloupec x
jednotku \(g_x=j^{s_x}\). Zobrazení \(\Gamma_s\) násobí obě materiálové
koleje všech buněk sloupce x jednotkou \(g_x\). CLK, CORR a bit p ponechá.

Platí samostatně pro oba řezy a pro celý krok

\[
C_p\Gamma_s=\Gamma_sC_p,\qquad
B\Gamma_s=\Gamma_sB,\qquad
F\Gamma_s=\Gamma_sF.
\]

**Důkaz.** Materiálové kontakty C jsou svislé, proto se oba jejich vstupy
násobí touž jednotkou. Jednotka zachovává a odráží sudost jejich rozdílu.
Na připuštěné větvi se střed, poloviční mezera i otočená mezera násobí
\(g_x\); odmítnutá větev je totožnost. CLK a CORR se nezměnily.

V B se materiálový střed a rozdíl násobí \(g_x\), kdežto zářivý střed a
rozdíl zůstávají. Platí \(h(g_xd)=h(d)\), nenulovost d se nemění a sudost
materiálového rozdílu je ekvivalentní. Obě podmínky B tedy zvolí stejnou
větev. Násobení J nebo J⁻¹ komutuje s \(g_x\), což dává požadovanou
rovnost výstupů. Změna bitu komutuje se vším uvedeným. Indukce platí pro
každý celý čas a také pro inverzní běh. □

Stejný důkaz připouští libovolné \(g_x\in\mathcal O^\times\) s
\(g_x\overline{g_x}=1\); zde stačí pět fází j.

## 3. Přesná věta o nečitelnosti

Nechť jsou dvě **celé počáteční soustavy**, tedy zdroj včetně připojeného
aparátu, svázány \(z'=\Gamma_sz\). Pak pro každý čas mají totožné:

- všechny CLK a CORR hodnoty v obou řezech C a B;
- globální bit, všechny přípustnosti C a všechny větve B;
- normu h a účet q každého jednotlivého slova;
- všechny jednotlivé Hermitovské a skalární kontaktní proudy.

Plyne to přímo z rovnosti \(F^t\Gamma_s=\Gamma_sF^t\) a z invariance
uvedených pozorování. Souhlasí také každý okamžik ukončení určený toutéž
minulostí těchto pozorování. Čekání dalších tisíc či milion kroků tedy
nedoplní chybějící rozdíl.

**Důsledek pro archiv.** Je-li kód paměti společnou fází všech nenulových
materiálových slov jednoho sloupce, nelze z něj za těchto předpokladů
vypsat různý radiační řídicí stav. Nelze také vypsat rozdílný materiálový
záznam do jiného sloupce, na který \(\Gamma_s\) nepůsobí. Ve vlastním
sloupci se případný výstup pouze společně otočí: nula zůstává nulou,
nenulovost a normy jsou stejné a všechny relativní fáze společně otočených
materiálových slov souhlasí. Nevzniká tak rozdělení fází do dvou různých
řídicích větví.

V #2364 a #2366 jsou všechna připravená k,l přesně takto svázána s k=l=0.
Proto jejich radiační řadič nerozpozná fáze ani při libovolně dlouhém
opakování. Padesát připravených vstupů a celé jejich periody byly znovu
spočteny vlastním enginem; souhlas úplných polí po otočení, radiačních
slov a všech stráží byl kontrolován po každém tiku i v mezilehlém řezu.

### Co tuto větu zachová

Libovolné další radiační zásoby, pevné CLK/CORR reference, nulová
materiálová slova nebo materiálový aparát v jiných sloupcích mohou být
započtené a mohou aktivně interagovat. Jestliže celé dvě přípravy stále
spojuje stejné \(\Gamma_s\), závěr se nezmění. Důkaz nepředpokládá, že
přidaná radiace nehybně stojí nebo že je B všude vypnuté.

### Co ji obchází

Pevná **materiálová** reference ve stejném sloupci, která se při změně
datové fáze neotočí, už nedává dvě přípravy spojené \(\Gamma_s\). Totéž
platí pro kód v relativní fázi dvou materiálových částí téhož sloupce nebo
pro vhodný radiační archiv. Věta tyto možnosti nezakazuje. Nativní příklad
s pevnou materiálovou referencí je v navazujícím souboru.

## 4. Další doložené překážky v přezkoumaných rodinách

V #2360 WRITE je materiál nulový, proto je B skutečně vždy totožností.
Každý C zachovává zbytek jednotlivého slova modulo \(1-j\). Příkazová
slova 2 a −J mají odlišné zbytky 2 a 3 v \(\mathbb F_5\). Návrat do
doslovného vstupního tvaru proto nemůže vyměnit příkazy. Zachovaný součet
CLK sloupce pak určí i původní vstup. SELECT má místo toho neměnné
vodorovné řádkové součty: (0,2) pro aktivní dvojici a (1,1) pro neaktivní.
Z nich plyne trvalá přípustnost nebo trvalé odmítání párování.

V #2362 je bit přenesen na druhý konec, ale jeho sloupcový součet zůstává
\(3+r\). Proto se nedostáváme z přenosu do nově přepsaného rozhodnutí.
Přímá kopie bez kompenzace by přidala \((\Delta R,\Delta H,\Delta Q)
=(w,2+\varphi,5)\), což daný uzavřený přístroj nedovolí.

V #2364 CORR všechna vodorovná slova zachovává, takže je zachován i
zářivý součet každého sloupce. #2366 již dovolí jeho vnitřní přeskupení
a střídání řídicího stavu. Tato změna však sama neruší materiálovou
fázovou souměrnost.

Tyto věty mají různé předpoklady. Nesmějí být slity do tvrzení, že H3
neumí zapisovat nebo měnit řízení: právě konkrétní nativní cesty v těchto
pracích dokazují opak v širších přípravách.

## 5. Co je potřeba pro RF-READ-L1

Materiálový rotorový záznam může uchovat rozdíl mezi dvěma proudy a
přitom jej dosud neumět vypsat do dalšího řadiče. Je-li tento rozdíl
celosloupcovou fází, je uvedená nečitelnost přesnou překážkou pro každé
rozšíření, které příslušnou souměrnost zachová.

Připojení pevné materiálové reference je skutečná změna celé přípravy.
Na dvouřádkovém toru by nahradilo existující rotorový partner; přidání
dalších řádků zase mění partnery lichého párování. Nelze proto převzít
již ověřený návrat F³¹² a přilepit za něj kontaktní porovnání, aniž se
znovu odvodí celý společný nativní běh. Vložení reference až po 312
krocích by bylo právě vnějším přepnutím portu, které zadání nepřipouští.

Otevřený spoj má přesný tvar: společná příprava zdroje, rotoru a pevné
reference musí sama dovést rozdílnou fázi k čtecímu kontaktu, přenést
výsledek do započtené paměti a vrátit celý zbývající aparát do společného
použitelného stavu. Nová dvoutiková čtečka dodává jeden skutečný nativní
stavební díl tohoto spoje; jeho napojení na původních 30 zdrojů #2352
dosud neprovedla.

## 6. Ověření a přesný stav

`trace_h3.py` používá pět celočíselných souřadnic v bázi ρ. Zdrojové
programy #2360–#2366 neimportuje. `verify_control.py` obnovuje přípravy
z jejich zveřejněných definic, provádí pouze celý neměnný krok F a
kontroluje účty, inverze a úplné stavy v obou řezech. Přepočítal 8 WRITE,
50 SELECT, 4 transferové, 50 Q47 a 50 Q28 příprav v celých periodách.
U Q47 je 22 500 porovnání celého tikového průběhu se sloupcovým otočením;
u Q28 dalších 1 500. Všechny předepsané první návštěvy úplných
připravených množin jsou rovněž kontrolovány.

Nové konstrukce mají samostatný konečný panel uvedený v dalším souboru.
Jde o výsledek odvozený se znalostí původních výsledků, v jedné relaci
a na jedné architektuře. Není to veřejně předregistrovaný nový průzkum,
vnější oponentura ani přijetí do Kánonu. RF-READ-L1 zůstává otevřené.
