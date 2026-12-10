# Záznam ověření pokračování

**NON-CANONICAL / L1 · 10. prosince 2026.** Výsledky byly známé před
konečným souhrnným přepočtem. Jde o výslovně odhalený rozbor; žádný běh
se zde nevydává za předregistrovanou veřejnou zkoušku ani fyzikální pokus.

## Co bylo skutečně přečteno

Základ je stále Public Canon v119 na main
`aec3b579fe6ec3c77d44a555bc2f773017ded43f`. Přesné matice #2346 a původní
H3 z #2358/#2360 zůstávají vstupem, připnutým v SOURCES.json. Nové zdroje
jsou #2352, #2354 a #2364; u #2366 byl použit popis rozsahu nové práce,
nikoli nezávisle zopakován její program. Rozsah četby i přesné revize jsou
v CONTINUATION-SOURCES.json.

Předchozí dvojtiková antiperioda a nativní proud 25 z #2352 jsou výslovně
přiznané. Z této práce neplyne nový objev samotného proudícího čtyřkruhu.

## Nové přiložené programy

Všechny programy používají jen standardní knihovnu Pythonu a celá čísla
nebo přesné racionální zlomky. Spouštějí se bez `-O`.

| Program | Přesný očekávaný výstup | Bytů | Hlavní obsah kontroly |
| --- | --- | ---: | --- |
| verify_current_bridge.py | current_bridge_results.json | 17930 | Celý kód P, L, N; 78 kvadratických koeficientů; skutečné H3 tiky a oba svědci |
| verify_local_energy_obstruction.py | local_energy_obstruction_result.txt | 906 | Laurentův symbol, všech pět fází, Galoisovy větve, stopová forma, polarizace |
| verify_c_ring.py | native_ring_result.txt | 2202 | Vlastní pětikoeficientový H3; úplná minimální slupka vždy přijímající třídy |
| verify_six_ring_witnesses.py | six_ring_witnesses_result.txt | 917 | Oba šestikruhové svědky v této druhé implementaci, všechny C/B řezy a inverze |
| verify_guarded_ring_minimum.py | guarded_ring_minimum_result.txt | 1528 | Úplných 71 131 polí do Q=16, včetně původních odmítacích podmínek |

Všech pět nových přepočtů skutečně prošlo na Linuxu x86_64 s CPythonem
3.12.16: návratové kódy 0, prázdný stderr, celé výstupy shodné.

Přesné otisky zdrojů a výstupů, prostředí a návratové kódy jsou
v continuation_verification.json. Obsahuje i otisk závislosti
exact_model.py. Dva kruhové přepočty používají verify_c_ring.py;
primární proudový přepočet používá samostatnou implementaci exact_model.py.

Souhrnný příkaz:

```sh
python3 -B verify_continuation.py
```

Kontroluje otisky všech šesti použitých matematických zdrojů, potom
spustí všech pět programů a porovná celé výstupy byte za bytem.
Původní čtyři programy a jejich záznam zůstaly nezměněné a mají vlastní
příkaz `python3 -B verify_all.py`.

## Nezávislé přepočty v této pracovní relaci

Hlavní výpočet znovu sestavil T a P přímo z matice D2 v oddělené
symbolické implementaci. Ověřil determinant vybraného minoru N rovný
−500 a identity obou násobitelů skutečných proudů v přesném oboru K.
Každý ze dvou šestikruhových svědků byl navíc na všech deseti úplných
ticích porovnán s původním veřejným core.py z #2360. Souhlasily celé
stavy, C a B řezy, větve, kontaktní proudy, účty a zpětný krok;
všech šedesát položek toku splnilo N I=400F.

Druhá samostatná pětikoeficientová implementace potvrdila oba svědky
i jejich plný účet. Další algebraický přepočet ověřil všech 78
kvadratických koeficientů proudového odečtu a všech pět fází transportního
symbolu. Zdrojové programy nejsou pouhým voláním původního H3 ověřovače.
Jde o oddělené implementace v jedné pracovní relaci, nikoli o vnější
vědeckou oponenturu.

## Důkaz a konečný výčet mají různé postavení

- Proudový odečet platí na celém nosiči jako kvadratická identita;
  kontrola všech koeficientů vyčerpává dané konečné polynomy.
- Překážka pozitivního místního čtení používá obecný důkaz pro všechny
  konečné sudé rozměry. Kód kontroluje jeho algebraické identity;
  konečný seznam rozměrů by tento závěr nenahradil.
- Minimum Q=16 v přijímající tříamplitudové třídě má algebraický důkaz.
- Rozšíření minima na všechny nulově součtové čtyřkruhové přípravy
  do Q=16 používá dokázanou konečnou mez koeficientů a úplný výčet.
  Je označeno candidate-C. Z tohoto výčtu se neodvozuje obecné minimum
  pro všechny H3 aparáty.
- Nativní příprava a čtení, místní energetický most, fyzikální výběr
  a úplný autonomní stav U nebyly tímto balíčkem odvozeny ani změřeny.

## Zachovaná reprodukce prvního zveřejněného stavu

První zveřejněný commit této poznámky je
`6a154bfe15eb0524e88350e8506ca84d6ca83ab4` v konceptu PR #2368.
Všech jeho 17 souborů bylo zpětně načteno z GitHubu a porovnáno s místním
obsahem i s otisky Git blob.

Na čistém tomto commitu proběhl také skutečný neformální přepočet
`python3 -B verify_all.py` na Linuxu aarch64 s CPythonem 3.11.2.
Návratový kód byl 0, stderr prázdný, všechny čtyři výstupy přesně stejné
a pracovní strom zůstal čistý. Souhrnný stdout měl 499 bytů a SHA-256
`818e17a875db9fd77e7ffc87c0480fb4cbaf166aa136404be9376e144e5a90bf`.

Běžný běh GitHub Actions číslo 48642015954 tohoto commitu skončil úspěšně
na x86_64 i aarch64 a prošla jeho souhrnná kontrola. **Tyto úlohy CI
nespouštějí zdejší ověřovače poznámky.** Nelze je proto vydávat za
vědecký přepočet této práce. Výše popsaný přepočet aarch64 byl zvláštní
skutečný běh; není formální dvouarchitekturní veřejnou bránou.

## Zveřejněné pokračování a skutečné opakování na aarch64

Úplný obsah pokračování byl zveřejněn jako commit
`a70faa0f3940f29d8cf4b1cc3388fc69efa5d352`. Všech jeho 36 souborů bylo
znovu načteno z GitHubu a porovnáno s připraveným obsahem i s otisky
Git blob. Nevycházelo se pouze ze zprávy, že odeslání větve uspělo.

Na čistém zveřejněném commitu se poté skutečně spustil
`python3 -B verify_continuation.py` na Linuxu aarch64 s CPythonem 3.11.2.
Všech pět programů znovu prošlo, návratový kód byl 0, stderr prázdný
a všechny jejich výstupy souhlasily byte za bytem. Pracovní strom zůstal
čistý. Souhrnný stdout měl 641 bytů a SHA-256
`9e15ebc388169d65360d1bbd20179c84c0bdf70bffea3a42e8a808b3af722af2`.
Před během souhlasily také všechny soubory s tamním SHA256SUMS, jehož
otisk byl `5168c655b5e6086ab14f708acb45978da3b855cb6b073da6c376d7c9156d9720`.

Oba skutečné záznamy aarch64 jsou v replays_aarch64.json. Původní čtyři
matematické programy se v pokračování nezměnily. Celkem tedy máme pro
všech devět programů shodné přesné výstupy na x86_64 a aarch64, s výše
uvedenými zdrojovými commity. Následující commit přidává tento záznam;
matematické zdroje, jejich vstupy a očekávané výstupy nemění.

Toto je **neformální opakování přesného výpočtu na dvou architekturách**.
Nevytváří zpětně předregistraci, formální veřejnou bránu ani nezávislé
fyzikální měření. Také konečný rozšířený výčet minima zůstává označen
candidate-C.
