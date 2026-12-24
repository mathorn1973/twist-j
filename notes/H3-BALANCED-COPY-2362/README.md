# H3 · Kopie za 50 tiků a za 16 tiků

**NON-CANONICAL · L1 · 12. 12. 2026**
Pracovní důkaz a konečný výpočet. [#2362](https://github.com/mathorn1973/twist-j/pull/2362) na revizi [0175e454](https://github.com/mathorn1973/twist-j/blob/0175e45471ca7825bb8cc9cd37c8f0620f878cba/probes/P-H3-REGENERATIVE-RECORD-TRANSFER-1/PROOF-NATIVE.md) přenáší záznam za devět tiků. Zde počítám jiné přípravy téhož pravidla.

## Co se zapisuje

Na toru 2 × 4 jsou v každé buňce čtyři slova. Píšu pouze CLK shora dolů podle y = 0,1,2,3. Obě materiální slova a CORR začínají všude nulou. Počáteční párování p = 0. V jednom sloupci je r = 0, v druhém r = w. Jejich pořadí určuje bit. Platí ρ = j², w = 1 − ρ, J = 1 + ρ. Čas n znamená stav po n úplných ticích včetně změny p.

| Příprava jednoho sloupce | První současná kopie | Výstup pro w | Periody 0, w | Celý tor | Q |
|---|---:|---|---|---:|---:|
| (r,0,2,−2) | 50 | (w,w,J,−2) | 10, 58 | 290 | 37 |
| (r,0,2,−1−ρ⁴) | 54 | (w,w,J,−1−ρ⁴) | 18, 26 | 234 | 27 |
| (r,−2ρ,0,ρ+ρ²) | 16 | (w,−J,w,ρ+ρ²) | 16, 34 | 272 | 27 |
| (r,2,0,2) | 25 | (w,J,w,2) | 10, 16 | 80 | 37 |

V každém řádku je výstup pro nulu slovně shodný se vstupem. V posledním řádku je při prvním zápisu opačné p. Zdroj se posuzuje v řezu zápisu, během vývoje se může změnit. Všechny řezy s oběma správnými slovy v jedné periodě jsou postupně {50,51}, {54,55}, {16,50}, {25,65}. Na druhém řezu se mohou lišit pomocná slova.

## Důkaz a kontrola

C odmítne dvojici, pokud d = (a−b)/2 není celé v ℤ[ρ]. Jinak při s = (a+b)/2 vrátí (s+ρd,s−ρd). Svisle se párují tři první dráhy a vodorovně CORR, vždy od souřadnic parity p k následující souřadnici cyklicky. Po C následuje místní B a přepnutí p. Materiální polorozdíl zůstává nulový. B1 vyžaduje nenulový polorozdíl, B2 by pro nenulové f vyžadovalo h(J)h(f)=0 v tělese, kde h(x)=x krát jeho komplexně sdružená hodnota. Proto vždy B0. Sloupce CLK jsou nezávislé, všechny ostatní dráhy zůstanou nulové.

C zachovává součet a h(a)+h(b)=2h(s)+2h(d), protože h(ρ)=1. Změna každého konce je dělitelná 1−j. Přijetí zůstává při obrácení zachováno, inverze použije ρ⁴. Nejprve se obrátí p a B, potom C na původním párování. Z toho plyne vratnost i na všech mezilehlých řezech těchto drah.

Účty jsou materiální součet M, radiační součet R, součet H všech h a Q = Tr(H)/2. Pro pomocná slova a,b vycházejí
(M,R,H,Q) = (0,w+2(a+b),h(w)+2h(a)+2h(b),5+2q(a)+2q(b)), kde q = Tr∘h/2.
V prvním řádku tedy (0,w,16+h(w),37). Platí h(w)+h(J)=4 a q(w)=5, q(J)=3, q(2)=8. Právě 2−J=w a také −2ρ−(−J)=w. Vrátit všechny pomocné hodnoty a ponechat obě kopie by zvýšilo R o w, H o h(w) a Q o 5. Zákaz čisté kopie trvá.

Konečný důkaz period v přiloženém programu vypočte od vstupu první návrat každého sloupce včetně p. Společný návrat nastává právě na násobcích obou period. Navíc program vkládá do množiny celý stav s p a odmítne jakékoli předčasné opakování. Pro první řádek je (w,w,J,−2) v řezech 50 a 51 modulo 58 a přesný nulový vstup se stejným p v řezu 0 modulo 10. První společná shoda s p = 0 je 50. Zpět k přípravě vede dalších 240 dopředných tiků.

## Co kopie skutečně řídí

V prvním řádku po 55 ticích vstupuje do kontaktu na hraně 12 stejný soused v = 1+ρ³. Na místě kopie je ve větvi nula −u a ve větvi w je +u, kde u = 1−ρ³. C(−u,v) dá na sousedovi ρ+ρ³, C(u,v) dá 1+ρ⁴. Oba kontakty projdou. Rozhoduje proměněný záznam, v řezu 55 už na místě neleží doslovné w.

Silnější pokus poskytuje poslední řádek. Po 65 ticích jsou sloupce (0,2,0,2) a (w,2,w,J). Při p = 1 se párují místa 1 a 2. Levý soused je v obou případech 2. Jediný místní rozdíl je právě kopie.

- C(2,0) = (J,w). Soused ztratí pět jednotek q.
- C(2,w) = (2,w). Rozdíl J není dělitelný dvěma.

Po 66 ticích lze bit číst na sousedovi jako J proti 2. Obě cílová slova jsou nyní w. Jde o skutečné rozhodnutí v C, nikoli o nedestruktivní čtení či spuštění B1/B2. Žádný zásah mezi přípravou a čtením nebyl proveden.

## Obnova a meze

První příprava má správný cíl pouze v řezech 50 a 51 modulo 290. Nikdy současně neobnoví zásobu a nezachová cíl ani za cenu vyprázdnění zdroje. Ve třetím řádku nastane po 256 ticích (0,−2ρ,r,ρ+ρ²), ve čtvrtém po 40 ticích (0,2,r,2). Zásoba i p se obnoví, zdroj je prázdný. Cíl mezitím správnou hodnotu ztratil. Ve čtvrtém řádku tak dalších 40 tiků obrátí přenos. Periodicky se vrací týž bit, jehož umístění určuje zachovaný součet každého sloupce. Samostatná volba nového vstupu, rozpoznání chvíle čtení i trvalý archiv zůstávají otevřené.

## Rozsah minima

Hledám společnou uspořádanou zásobu a,b nezávislou na r, jediný prázdný cíl, zdroj v 0, jinak nulové dráhy. Sousední a protilehlý cíl pokrývají kruh až na odraz a změnu počátečního p. Cena je q(a)+q(b) na sloupec. Výstupní pomocná slova jsou volná. Neomezuji dobu. Každé slovo má jediný pětičlenný zápis s minimem koeficientů nula, protože jedinou relací je násobek součtu všech pěti mocnin. Platí

2q(x) = Σ_{i<k}(xᵢ−xₖ)² ≥ 5D²/2,

kde D je rozpětí. Krajní dvojice přispěje D² a každý ze tří zbývajících koeficientů vůči krajům aspoň D²/2. Pro q ≤ 16 tedy D ≤ 3. Kladná určitost a vratnost zaručují konečnou periodu bez předperiodické části. Časy obou větví jsou slučitelné právě při shodě modulo největší společný dělitel period.

Pro každý cíl prošlo 40 261 dvojic v obou fázích. Minimum ceny je **11** v obou polohách. Při této ceně a p = 0 je minimum 54 tiků pro y = 1 a 16 pro y = 2. Pro y = 1 při p = 1 stačí 53 tiků, což odrazem dává y = 3 při p = 0. Pro přímé rozlišení na stejném sousedovi hned následujícím kontaktem je minimum **16** v obou polohách. Do ceny 16 nebyla nalezena žádná obnova obou pomocných slov s prázdným zdrojem při nepřerušeném zachování cíle od kopie. Stačí sledovat jednu periodu větve w, neboť při jejím návratu je cíl prázdný. Závěry se nevztahují na jiné abecedy, větší tor ani aktivní materiál.

## Reprodukce

Spusťte `python3 h3_2362.py` bez přepínače −O. Python 3.10 nebo novější, pouze standardní knihovna. Nezávislý výpočet používá pět cyklických koeficientů. Volitelný argument je cesta k [původnímu verify.py](https://github.com/mathorn1973/twist-j/blob/aec3b579fe6ec3c77d44a555bc2f773017ded43f/reproduce/h3-referenced-record/verify.py). Po kontrole SHA-256 se spustí srovnání se čtyřkoeficientovým pravidlem, pouze s šířkou NX = 2. Oba běhy prošly. Shoda po C, po B i při inverzi ve všech 1 752 ticích obou pořadí sloupců. Jde o nezávislou implementaci v rámci tohoto přezkumu, bez externí oponentury.
