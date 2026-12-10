# Nativní čtení relativní materiálové fáze

**NON-CANONICAL · L1 · nová připravená konstrukce.**

## Výsledek

Pevná materiálová reference ve stejném sloupci umožňuje skutečnému H3
převést jednu z pěti fází do radiačního záznamu. Nejmenší zde předložený
první krok má účet 32. Se sousedním příjemcem má účet 34 a během dvou
nativních tiků zapíše

\[
\mathrm{CORR}(1,0)=
\begin{cases}
-\rho,&k=r,\\
-\rho^2,&k\ne r.
\end{cases}
\]

Příjemce začíná vždy se stejnou hodnotou −ρ. Celý přístroj se sám
vrací po 30 ticích a měření opakuje. Vložený rozvrh kontaktů, výměna
portu ani rozhodnutí počítače zde nejsou: celou dobu běží jediný zákon F.

**Záznam je v tomto periodickém přístroji dočasný.** Na úplném návratu
se vrátí i příjemce do své počáteční hodnoty. Není to dosud vyčištěná
čtečka, která by po společném návratu zanechala samostatný trvalý archiv.
Připojení této přípravy ke zdrojům #2352 také není odvozeno.

## 1. Úplná příprava

Použije se značený tor \(2\times4\), původní čtyři koleje MAT0, MAT2,
CLK, CORR a počáteční bit p=0. Položme \(u=j^k\), \(v=j^r\),
\(J=1+\rho\), \(\rho=j^2\). Fáze r je pevná kalibrace reference,
k je vstupní data. Všechny nezobrazené buňky i koleje jsou nula.

| Buňka | MAT0 | MAT2 | CLK | CORR |
|---|---|---|---|---|
| \((0,0)\) | u | −u | 2J | 0 |
| \((0,1)\) | −v | −v | 2J | 0 |
| \((1,0)\), varianta s příjemcem | 0 | 0 | 0 | −ρ |

Pro pevné r je celý aparát totožný pro všech pět k. Výsledek tedy není
obsažen v pomocné přípravě. Jediné měněné vstupní souřadnice jsou
skutečná data u a −u. Reference není nezapočtenou značkou „nahoru“:
jsou to dvě konkrétní materiálová slova −v.

## 2. První tik: vlastní porovnání

Na první svislé shodě C se porovnávají dvojice (u,−v) a (−u,−v).
V \(\mathcal O/2\mathcal O\cong\mathbb F_{16}\) jsou všechna j^k
navzájem různá.

Je-li k≠r, obě materiálové dvojice odmítnou. Materiálová poloviční
mezera v \((0,0)\) je nadále d=u a zářivá mezera je f=J.
Platí \(h(f)=\Theta h(d)\), takže skutečný B1 dává

\[
(u,-u,2J,0)\longmapsto(Ju,-Ju,J+1,\rho).
\]

Je-li k=r, první kontakt (u,−u) otočí obě slova na \((\rho u,-\rho u)\),
zatímco druhý kontakt (−u,−u) je nezmění. Materiálový rozdíl na obou
zasažených buňkách je lichý. B proto odmítne a CORR zůstane nula.

Párování CLK nic nemění, protože jeho obě pracovní hodnoty jsou stejné.
Vodorovné C buď spojuje nuly, nebo nulu s lichým −ρ a odmítne. Na ostatních
buňkách není aktivní B. Rozlišení je tedy přesným důsledkem původních
paritních a normových podmínek F.

## 3. Druhý tik: zápis do souseda

Při k=r vidí soused stále dvojici CORR (0,−ρ), která pro rozdíl liché
parity odmítne. Příjemce zůstane −ρ.

Při k≠r vidí následující skutečné vodorovné párování dvojici (ρ,−ρ).
Její střed je nula a C otočí mezeru o ρ. Na příjemci proto vznikne −ρ².
Materiál příjemce je nulový, takže B toto nové slovo nezmění.

Rozdíl mezi dvěma příjmy je vytvořen místním nativním kontaktem. Obě
výstupní hodnoty mají stejnou normu a účet 2; obsah informace je v jejich
fázi. V této konstrukci však lze skutečně doložit další kontakt, který
takto získaný rozdíl použije, viz oddíl 6.

## 4. Účty, palivo a vratnost

Bez sousedního příjemce jsou celé účty

\[
(M,R,H,Q)=(-2j^r,\ 4J,\ 4+8\Theta,\ 32).
\]

S příjemcem jsou

\[
\boxed{(M,R,H,Q)=(-2j^r,\ 4J-\rho,\ 5+8\Theta,\ 34).}
\]

Všech 32 slov a bit patří do stavu. Čtyři materiálová slova mají
celkový účet 8. Dvě CLK hodnoty 2J mají celkový účet 24. Přidané
CORR=−ρ má účet 2. Nečerpá se žádná nezapočtená zásoba.

V aktivní větvi první B zvedne součet účtů materiálové dvojice o 2.
CLK klesne z účtu 12 na 8 a nová CORR=ρ má účet 2. Celý účet se tedy
přesně zachová. Následný přenos mezi protilehlými CORR slovy jejich
normy nemění. Zpětné působení na data a referenci je skutečné a je
uchováno v celém poli; nevydává se za čtení bez zásahu.

Každý krok má původní inverzi: nejprve stejný involutivní B, potom
opačnou rotaci připuštěných C při předchozím bitu. Vlastní program
kontroluje obě části po každém tiku.

## 5. Opakování bez vnějšího zásahu

Vlastní úplný přepočet všech 25 dvojic (r,k) potvrzuje

\[
F^{30}E(r,k)=E(r,k)
\]

a žádný dřívější úplný návrat. Tvrzení o této periodě je v tomto balíku
přesný konečný výsledek; není nahrazeno odhadem nebo výsledkem převzatým
z jiného přístroje. Kód kontroluje všechna celá pole při každém kroku.
Stejný fyzický příjem se tedy opakuje v časech \(2+30n\).

V 30. tiku se obnoví i původní příjemce −ρ. Toto zařízení proto samo
nepřičítá výsledek do stále se měnícího archivního čítače. Výsledek má
přesné čtecí okno v periodickém běhu, ne závěrečný nevratný reset.

## 6. Získaná radiační fáze řídí další skutečný materiálový kontakt

Příjemce lze rozšířit nezávislým materiálovým rotorem s fází l. Položme
\(D=Jj^l\) a nahraďme jeho dvě buňky takto:

| Buňka | MAT0 | MAT2 | CLK | CORR |
|---|---|---|---|---|
| \((1,0)\) | D | −D | ρ² | −ρ |
| \((1,1)\) | −D | D | 0 | 0 |

První sloupec zůstává uvedeným porovnávačem. Celé účty jsou nyní

\[
(M,R,H,Q)=(-2j^r,\ 4J-\rho+\rho^2,\ 6+12\Theta,\ 48).
\]

V prvním tiku se rotor v obou větvích otočí na fázi ρD. Pokud se do
CORR příjemce ve druhém tiku dostalo −ρ², jeho CLK=ρ² dává zářivou
mezeru ρ² a B2 zmenší materiálovou mezeru z ρD na \(\rho j^l\).
Při staré CORR=−ρ zůstává rozdíl vůči CLK lichý a B odmítne.

Před třetím tikem má protější přijímací buňka \((1,1)\) v obou větvích
totožný kompletní stav \((-\rho D,\rho D,0,0)\). Potká však skutečného
partnera s materiálovou mezerou ρD nebo \(\rho j^l\). První pár přijme
a otočí; druhý odmítne. Po následné reciproční B1 je proto rotor

\[
D_3=
\begin{cases}
\rho^2D,&k=r,\\
\rho D,&k\ne r.
\end{cases}
\]

Je to skutečný řetězec **vstupní relativní fáze → nově vzniklé CORR slovo
→ následující materiálové rozhodnutí**, v jednom neměnném běhu F.
Nezávislá fáze l nemění pomocnou přípravu.

### Zachovaný záporný výsledek úplného návratu

Přepočet všech 125 trojic (r,k,l) našel první úplný návrat přípravy
včetně všech pomocných slov po 80 ticích pro k=r a po 110 ticích
pro k≠r. Připustíme-li na návratové ploše libovolnou novou fázi rotoru,
nenastane žádný dřívější návrat ani tehdy. Při tomto prvním návratu je
rotorová fáze znovu přesně l. Dočasný rozdíl z třetího tiku se tedy zatím
nepodařilo zachovat jako čistý koncový zápis.

Samostatný zachovaný průzkum mění rotor J/J⁻¹, umístění protějšího
materiálového ramena v řádku 1/3 a všech pět CLK fází. Všech 40
zkoušených cest s daty k=0,1 má návrat bez čistého posunu rotoru.
Jde pouze o tuto konečnou třídu: není to zákaz všech doplněných rezervoárů
nebo jiných nativních geometrií. `RECEIVER-SCAN.json` uchovává i tyto
neúspěšné varianty.

## 7. Použití pro sloupcový rotorový archiv

Tato konstrukce obchází fázovou souměrnost přesně tím, co v čistých
rotorech #2364/#2366 chybí: reference −j^r je ve stejném materiálovém
sloupci a při změně vstupní fáze se neotočí. Pevná radiační reference
sama by nestačila.

Společným násobením všech slov nenulovým D, jehož zbytek modulo 2
je invertibilní, lze přípravu přenést i na jinou společnou amplitudu.
C pak zůstává lineární a zachová stejné parity; obě normové podmínky B
se násobí týmž nenulovým h(D). To pokrývá amplitudy J^a. Účty se však
skutečně násobí h(D) v Hermitovské složce a musí se přepočítat; není to
bezplatná změna slov. Ani toto pozorování samo nepřipojuje referenci
k již běžícímu F³¹² rotoru.

Další požadavek je společná příprava s tímto rotorem, autonomní uvedení
čtecí reference do kontaktu a uchování výsledku při návratu zbytku
aparátu. Původní třicetifázová rodina proudů #2352 tu přímo neběží.
Zdejší kladný výsledek proto není uzávěrou RF-READ-L1.

## 8. Ověřovací soubory

```bash
python3 verify_control.py > RESULTS.json
python3 scan_receiver.py > RECEIVER-SCAN.json
```

`trace_h3.py` je vlastní celočíselný pěti-souřadnicový engine.
`verify_control.py` ověřuje 25 prvních zápisů s Q32, 25 úplných cyklů
s Q34 a 125 celých návratů rozšíření Q48, vedle původních čtyř prací.
Vše je na přesném toru 2×4; žádný jednotlivý C se nevolá jako vnější
operace mezi tiky. Každý skutečně provedený krok je pouze F.

První pracovní pokusy byly zkoušeny také v připnutém původním `core.py`;
nový program je následně zopakoval odděleně napsaným enginem. Je to
přiznaný průzkum se znalostí výsledků, nikoli slepá předregistrace.
Matematická konstrukce, konečný přepočet a nedokončené napojení zůstávají
výslovně oddělené. Žádné tvrzení se tím nepovyšuje do Kánonu.
