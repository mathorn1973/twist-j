# Původ, nezávislé přepočty a hranice ověření

**NON-CANONICAL. Žádné tvrzení o nové veřejné předregistraci.**

## Výchozí stav a zdroje

Práce navazuje na naši veřejnou poznámku
`b93af33dd7dc2f204f8b0972ecbcd643fefae910` a na zdroj #2352
`1317209e2fa3a8165513d9910f866e9348dc09e6`.
Při pokračování byly živě znovu načteny main a veřejné větve. Main zůstal
`aec3b579fe6ec3c77d44a555bc2f773017ded43f`, aktivní Canon v119.
Ověřený CANON má SHA-256
`3e88ebe52bafbcb521285dbe8ce907ee3324975c1563791575d7aa5d89b77b3d`.

Pro přezkum nových řadičů byly načteny přesné revize:

| PR | Revize |
|---:|---|
| 2360 | `62d2bd4c75e0f9d89b1c874c96fd101e944181b7` |
| 2362 | `0175e45471ca7825bb8cc9cd37c8f0620f878cba` |
| 2364 | `f0c81632bda48a40c921c9702d57bca8fb51dbb7` |
| 2366 | `39cad26fa56e1064387db56b2d17652b55c851df` |

Jejich použité veřejné soubory jsou připnuté v `control/source/manifest.json`;
program `verify_control.py` ověřuje i jejich skutečné bajty. Nepoužívá je
jako výpočetní jádro. Přečteny byly také rozsahová poznámka #2356
`ce61709e75615608011f66f8b8f179ec48dd34c2` a poznámka o proudech #2368
`99dafe8106f36c68b8e6955cd47da3fd33326af2`; jejich kód zde nebyl spuštěn
ani jejich výsledky vydávány za naše nové přepočty.

`search/source_core.py` je přesný veřejný `core.py` ze zdroje #2352,
Git blob `f999767169582e88e1a3053b256bd07409da3082`, 6208 bajtů,
SHA-256 `72e6bda7a614db95d0e8e6af749be5f2ce0625bec7ab08b6f3c76fb76d095199`.
Slouží pouze konečným průzkumům nástavců. Původní Apache-2.0 licence
repozitáře a jeho hlavička jsou zachovány. Ostatní převzaté zdroje z téhož
repozitáře mají stejný původ; nová aritmetika zapisovače, čtečky a překážek
je napsaná samostatně.

## Dvě implementace F312

První používá čtyři koeficienty v bázi j. Druhá používá pět celých
souřadnic v bázi rho, `v_i=5c_i−sum(c)`. Druhá byla napsána z matematické
přípravy a cílové věty bez čtení prvního verifikačního programu. Očekávaná
matematická tvrzení byla sdílena; není to slepá zkouška bez znalosti výsledku.

Obě implementace skutečně provedly všech 750 vstupů a 234000 původních tiků.
Obě ověřily úplnou koncovou rovnost, všechny průběžné účty a lokální inverze.
Doslovná globální inverze je navíc ověřena u 30 nulových pamětí v prvním
kódu, v druhém se u těchto 30 průběhů obrací každý úplný tik. Zvláštní
3750stavový panel kontroluje odvozenou jednu- či dvoutikovou normální mapu.

Po dokončení druhého výpočtu byly jeho program a výstup svázány otisky
v `independent/INDEPENDENT-FREEZE.json`. Dodatečný `compare_receiver.py`
ověřil všech 750 uložených paměťových posunů, účtů Q, čtveřic skalárních
a Hermitovských proudů, B četností a nejmenších úplných period. Hermitovské
hodnoty převádí mezi bázemi přesně. **Neprovádí nové trajektorie a netvrdí
porovnání všech bajtů všech mezilehlých stavů.**

| Výstup | SHA-256 |
|---|---|
| První 750stavový výpočet | `8ae1b815dcc42c5b9ecf4cde367a5aff3f20f4fb23991da923943b342e32580a` |
| Normální návratová mapa | `be90f89986caf74ef8fae8ad4c88c7e69db40a136b6c7a66653596222596014d` |
| Druhý 750stavový výpočet | `29ec2e48f2c26aa28800d61246df3dbb078a52ed16d4aedf56f686a2dc6c3032` |

## Zachované opravy kontrolních předpokladů

První audit nové přípravy narazil na pomocný počet 26 místo 52 aktivních
lichých B tiků. Příprava a cílová mapa se nezměnily. Původní kód a otisk
jsou zachovány v `native/first-audit/`, výklad opravy v `native/CORRECTION.md`.
Původní pracovní běhové texty nejsou součástí veřejného balíku; rozhodující
chybná rovnost a návod k reprodukci jsou uvedeny v čistém popisu výsledku.

Druhý audit se při prvním pokusu zastavil ještě před prvním tikem na
chybném pomocném součtu H: použil `18h(d)+16+4h(c)` místo správného
`18h(d)+24+4h(c)`. Opomenutých osm je počáteční norma dvou CORR slov
±2rho^k. Oprava nastala před konečným během a před zmrazením druhého kódu;
neměnila aritmetiku, H3, přípravu ani koncovou větu. Následný celý běh prošel.

Původní test porovnávače Q34 na třiceti ticích je zachován samostatně
v `control/INITIAL-BIT-RESULTS.json`. Odhalil nevrácenou pomocnou zásobu
při p=1 a nerovnosti. Následný předem omezený průzkum návratů do 1000 tiků
skončil u všech 50 vstupů již na nejmenší periodě 30 nebo 70. Starý výstup
se nepřepsal; oba panely a jejich oddělené otisky jsou přiloženy.

## Co zachovávají neúspěšné průzkumy

`search_vertical.py` vyhlašuje 2500 společných CLK nástavců a okno 420.
`search_active_receiver.py` vyhlašuje 900 společných aktivních přijímačů
a okno 1560. Všechny původní sloty při přípravě zachovávají. Požadují jeden
společný čas návratu původních 32 slov a bitu a disjunktní úplné pomocné
výstupy mezi oběma směry všech 30 vstupů. Žádný kandidát tuto podmínku nesplnil.

Odmítnutí kandidáta může skončit po prvním zdrojovém vstupu, který již
vyloučí společný čas. Po dosažení úplné periody se zbytek konečného okna
odvodí z již získané periody. Počty 2 841 438 a 2 659 894 označují skutečně
provedené tiky. Původní menší průzkum 100 kořenových nástavců
je uchován zvlášť, ale je podmnožinou 2500, nikoli další nezávislou třídou.

Je to konečný výsledkově otevřený průzkum. Netvrdí obecnou nemožnost,
minimum zásoby, dolní mez času ani vyčerpání všech materiálových referencí.

## Reprodukce a vědecký stav

`verify_all.py` spouští devět jednotlivých programů. Každý musí skončit
s návratovým kódem 0, prázdným stderr a přesně shodným stdout. Souhrnný
manifest váže všechny veřejné soubory včetně vnořených původních manifestů.
Volba `--search` opakuje dva konečné průzkumy v dočasné kopii a také
vyžaduje shodu výsledných JSON bajtů. Žádný program nepřistupuje na síť.

Nové běhy proběhly na Linuxu x86_64 v jedné relaci. Dvě implementace a
oddělená důkazová oponentura poskytují kontrolu uvnitř této relace.
Nejsou vnější vědeckou oponenturou ani veřejným dvojarchitekturním přijetím.
Závěrečné opakování všech devíti programů i obou průzkumů prošlo
s přesnou shodou uložených bajtů. Místní statické kontroly repozitáře
a jeho 253 jednotkových testů rovněž prošly. Stručný strojový záznam je
v [LOCAL-VERIFICATION.json](LOCAL-VERIFICATION.json); není formální RUN
z veřejné předregistrované sondy.

**Přečtené:** uvedené zdrojové revize a aktuální veřejná autorita.
**Spuštěné:** přiložené celočíselné programy a vymezené průzkumy.
**Přepočtené:** autonomní mapa, skutečné proudy, účty, inverze, normální
cykly, místní invarianty, izolátor, čtečka a její oba počáteční bity.
**Nesestrojené:** společný autonomní nosič starého zdroje, výsledné
relativní paměti a čtení s obnovením úplné zásoby. RF-READ-L1 zůstává otevřené.
