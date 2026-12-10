# Čtyřkruh s odmítanými kontakty: úplný konečný audit do Q=16

**NON-CANONICAL · candidate-C · výsledek odhalený před sepsáním konečné
kontroly.** Jde o nezávislý místní konečný přepočet, nikoli předem
zapečetěnou veřejnou zkoušku či obecné minimum všech H3 aparátů.

## Přesný rozsah

Na úplném H3 toru \(2\times4\) je materiál nulový, jeden sloupec CLK
nese čtyři slova \(x_0,x_1,x_2,x_3\in O\), jejich úplný součet je
nula a všechna ostatní slova jsou nulová. Ponecháváme původní
přijímací/odmítací podmínku každého kontaktu C a skutečný přepínací bit.
B je za těchto předpokladů identita. Zkoumaný účet je
\(Q=\sum_{k=0}^3q(x_k)\).

Oproti analytické tříamplitudové třídě se zde **nepředpokládá přijetí
kontaktů**, shodný zbytek slov modulo dva ani předem určená perioda.
Výčet zahrnuje všechny stavy této třídy s \(Q\le16\) a rozkládá je na
úplné oběhy skutečného pravidla. Není zavedeno žádné ztotožnění prostorovým
posunem, změnou znaménka ani fází.

## Proč je koeficientový limit úplný

Zapišme slovo v kanonické bázi \(z=z_0+z_1j+z_2j^2+z_3j^3\),
\(z_i\in\mathbb Z\). Potom

\[
q(z)=\frac{5\sum_i z_i^2-(\sum_i z_i)^2}{2}.
\]

Pro libovolný vybraný koeficient \(u=z_i\) a zbývající tři
\(y_1,y_2,y_3\) položme \(w_k=y_k-u/2\). Přesné doplnění čtverců dává

\[
q(z)=\frac54u^2+
\frac12\left(5\sum_{k=1}^3w_k^2-\left(\sum_{k=1}^3w_k\right)^2\right)
\ge\frac54u^2.
\]

Poslední závorka je nezáporná, protože
\((\sum w_k)^2\le3\sum w_k^2\). Z \(q(z)\le16\) proto plyne
\(5z_i^2\le64\), tedy přesně \(|z_i|\le3\). Kód nemusí hádat rozsah
koeficientů ani předpokládat chování mimo hledanou oblast.

Průchod všech \(7^4\) čtveřic koeficientů poskytne 431 slov s
\(q\le16\). Všechny uspořádané dvojice slov s přípustným účtem se
seskupí podle úplného součtu; dvojice se součty \(s\) a \(-s\) se
spojí, pokud jejich součet účtů nepřekročí šestnáct. Tím vznikne přesně
celá hledaná množina čtyřslovných stavů, bez pravděpodobnostního výběru.

## Výsledek

Výčet obsahuje **71 131 počátečních polí při bitu nula**, tedy
142 262 úplných stavů při ponechání obou bitů. Každý úplný oběh má svůj
řez s bitem nula. Rozklad dvoutikové permutace těchto řezů proto zahrnuje
všechny úplné oběhy, nikoli jen ty nalezené jedním počátkem.

| Nejmenší úplná perioda | Počet oběhů |
|---:|---:|
| 2 | 62 621 |
| 10 | 1 702 |
| Celkem | 64 323 |

Bylo zkontrolováno celkem 142 262 skutečných kruhových tiků.
Na každém oběhu se integrovaný Hermitovský proud shoduje na všech čtyřech
kladně orientovaných fyzických spojích, což současně kontroluje místní
účet při úplném návratu.

**Při \(Q<16\) je každý integrovaný Hermitovský i skalární proud nulový.**
Při \(Q=16\) má šestnáct oběhů nenulový Hermitovský proud; osm z nich
má také nenulový skalární proud. Všechny mají periodu deset a všechny
jsou ve známé vždy přijímající tříamplitudové třídě. Každý skalární
proud činí \(+25\) nebo \(-25\) na každém ze čtyř spojů.

Výčet tedy dává přesnou konečnou podporu ostrého minima **\(Q=16\)**
pro nenulovou cirkulaci v této širší nulově součtové čtyřkruhové třídě,
včetně všech odmítaných kontaktů. Existence při šestnácti je navíc
doložena přímým oběhem \((2,0,-2,0)\).

Nad \(Q=16\) nebylo hledáno; pro důkaz dolní meze to není potřeba.
Nenulový úplný součet, aktivní B, obecné dvourozměrné osazení a větší
geometrie zůstávají mimo tento závěr.

## Opakování a stav důkazů

```text
python verify_guarded_ring_minimum.py
```

Kontrola používá pouze standardní knihovnu a sousední
`verify_c_ring.py`, který implementuje kruhovou aritmetiku pěti koeficienty.
Neimportuje původní H3 kód ani novou primární implementaci proudového mostu.
Výstup `guarded_ring_minimum_result.txt` obsahuje úplné počty podle účtu
a periody, přesného svědka a řádek `GUARDED FOUR RING MINIMUM PASS`.

Algebraický limit koeficientů je obecný důkaz. Hodnoty výčtu, rozklady
oběhů a nulové proudy mají zde stav **candidate-C**, s výslovným
přiznáním předchozí znalosti výsledku. Původní místní běh byl následně
zopakován ze zveřejněného commitu na aarch64; všechny výstupy se přesně
shodovaly. Přesné zdroje a záznamy uvádí
[záznam pokračování](VERIFICATION-CONTINUATION.md). Nejde o externí
vědeckou oponenturu, předregistrovanou dvouarchitekturní veřejnou zkoušku
ani povýšení do Kánonu.

Poslední měřený běh: Linux, x86_64, CPython 3.12.16; čas 2 908 ms,
největší rezidentní paměť 25 900 KiB, návratový kód 0 a prázdný stderr.
Jde o provozní údaje tohoto místního přepočtu, nikoli přenosný časový limit.
Měření času a paměti nemění deterministický vědecký stdout.

```text
verify_guarded_ring_minimum.py SHA-256
33e4075c285be68890dd17457f93ea556df4d2e0cfc62e9c85948fd7107173cb

guarded_ring_minimum_result.txt SHA-256
aba410c0a1fcbbb3bb7275eb68af2e3806799a2720686145e8ddc6ed37632d99
```
