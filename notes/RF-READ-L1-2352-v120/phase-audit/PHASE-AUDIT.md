# Všech šest proudových tabulek a jeden společný harmonický rozlišovač

**NON-CANONICAL · podklad pro v120 · candidate-T / candidate-C.**

Zdroj: TWIST-J [PR #2352](https://github.com/mathorn1973/twist-j/pull/2352),
revize `1317209e2fa3a8165513d9910f866e9348dc09e6`.
Tento rozbor nepřijímá žádné tvrzení do Kánonu. Týká se přesně třiceti
počátečních stavů v uvedené revizi, nikoli libovolného materiálu či libovolného
stavu H3.

## 1. Hlavní výsledek

V okruhu \(\mathcal O=\mathbb Z[\rho]\), kde \(\rho^5=1\) a
\(1+\rho+\rho^2+\rho^3+\rho^4=0\), položme

\[
J=1+\rho,\qquad h(d)=d\overline d,
\qquad A(d)=J\bigl(h(d)-2\bigr)-\rho^3.
\]

Pro všechny tři materiály \(d\in\{1,J^2,J^{-2}\}\), každou fázi
\(k\in\{0,1,2,3,4\}\) a oba počáteční bity \(p\in\{0,1\}\) platí

\[
\boxed{\operatorname{sgn}W_Q(d,k,p)
=\operatorname{sgn}\!\left[(2p-1)\operatorname{Tr}\bigl(A(d)\rho^k\bigr)\right].}
\]

Výraz uvnitř znaménka nikdy není nula. Používá pouze součet, součin,
celá čísla, konjugaci a algebraickou stopu. Materiál vstupuje svým skutečným
\(h(d)\), takže není třeba ručně volit tři různé vzorce podle označení rodiny.
Tento výraz je matematická funkce stavu. Jeho zápis sám nepředstavuje
nativní realizaci násobení, stopy, porovnání se znaménkem ani paměti.

Přesné koeficienty jsou

\[
A(1)=\rho^2+\rho^4,\qquad
A(J^2)=3J-4\rho^3,\qquad
A(J^{-2})=2\rho^3.
\]

| Materiál | \(k=0\) | \(k=1\) | \(k=2\) | \(k=3\) | \(k=4\) |
|---|---:|---:|---:|---:|---:|
| \(\operatorname{Tr}(A(1)\rho^k)\) | −2 | 3 | −2 | 3 | −2 |
| \(\operatorname{Tr}(A(J^2)\rho^k)\) | 13 | −2 | −22 | −2 | 13 |
| \(\operatorname{Tr}(A(J^{-2})\rho^k)\) | −2 | −2 | 8 | −2 | −2 |

Nezávisle napsaný celočíselný výpočet reprodukoval všech 380 tiků třiceti
úplných period. Následné porovnání s připnutým `core.py` souhlasilo v celých
polích po každé části C i B, bitech, všech větvích B, každém proudu C
i celých zachovaných účtech.

## 2. Všech třicet toků

\(W_Q\) je celoperiodický skalární přenos přes **každou** kladně orientovanou
vodorovnou hranu. Střední proud je přesný poměr \(W_Q/T\).

| \(d\) | \(p\) | \(T\) | Úplný \(Q\) | \(k=0\) | \(k=1\) | \(k=2\) | \(k=3\) | \(k=4\) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| \(1\) | 0 | 14 | 80 | 5 | −5 | 5 | −5 | 5 |
| \(1\) | 1 | 14 | 80 | −5 | 5 | −5 | 5 | −5 |
| \(J^2\) | 0 | 12 | 160 | −5 | 5 | 5 | 5 | −5 |
| \(J^2\) | 1 | 12 | 160 | 5 | −5 | −5 | −5 | 5 |
| \(J^{-2}\) | 0 | 12 | 160 | 15 | 15 | −15 | 15 | 15 |
| \(J^{-2}\) | 1 | 12 | 160 | −15 | −15 | 15 | −15 | −15 |

Ve všech případech se vrací celé pole i bit. Každý svislý proud je nulový
v každém tiku, nikoli pouze v součtu. Hermitovský přenos přes každou
vodorovnou hranu je

\[
W_H=\frac{W_Q}{5}(2+\varphi),\qquad
\varphi=-\rho-\rho^4.
\]

Úplné lineární účty jsou \(L_m=L_r=0\). Hermitovský účet je postupně
\(40\), \(104-48\varphi\), \(56+48\varphi\). Dvě rodiny s \(Q=160\)
tedy nemají shodný celý Hermitovský účet.

## 3. Menší koeficienty při známém materiálu

Když je materiál určen jako součást čtecího kontextu, stačí

\[
\alpha_1=\rho^2+\rho^4,\qquad
\alpha_{J^2}=1+\rho,\qquad
\alpha_{J^{-2}}=\rho^3,
\qquad R_d(k)=\operatorname{Tr}(\alpha_d\rho^k).
\]

| \(d\) | \(R_d(0)\) | \(R_d(1)\) | \(R_d(2)\) | \(R_d(3)\) | \(R_d(4)\) |
|---|---:|---:|---:|---:|---:|
| \(1\) | −2 | 3 | −2 | 3 | −2 |
| \(J^2\) | 3 | −2 | −2 | −2 | 3 |
| \(J^{-2}\) | −1 | −1 | 4 | −1 | −1 |

Všechny tři rodiny mají shodné znaménkové pravidlo

\[
\operatorname{sgn}W_Q=-(−1)^p\operatorname{sgn}R_d(k).
\]

Pro celý přenos, nikoli jen jeho směr, platí

\[
W_Q=
\begin{cases}
(−1)^p(1-2R_d(k)),&d=1\text{ nebo }J^2,\\
(−1)^p(9-6R_d(k)),&d=J^{-2}.
\end{cases}
\]

Tyto vzorce lze odvodit z jediné stopové identity. Pro
\(\alpha=\sum_{r=0}^4c_r\rho^r\), \(c_r\in\mathbb Z\), je

\[
\boxed{\operatorname{Tr}(\alpha\rho^k)
=5c_{-k\bmod5}-\sum_{r=0}^4c_r.}
\]

Důkaz: stopa jedničky je 4, stopa každé jiné páté odmocniny je −1.
Pokud \(\alpha\) obsahuje jednou každou z \(r\) vybraných fází, je odečet
\(5-r\) na opačné množině těchto fází a \(-r\) na jejím doplňku.
První dvě rodiny mají právě dvě záporné proudové fáze při \(p=0\), třetí
má jedinou.

### Přesně omezená minimálnost

V třídě jediného odečtu \(\operatorname{Tr}(\alpha\rho^k)\), kde
\(\alpha\) je celočíselný součet kořenových členů a směr se určuje jeho
nenulovým znaménkem, stačí a je třeba nejméně **2, 2, 1** nenulových
kořenových členů pro tyto tři rodiny. Jeden nenulový člen \(c\rho^r\)
dává jeden výjimečný odečet \(4c\) a čtyři shodné odečty \(-c\). Proto
nemůže rozdělit fáze v poměru 2 : 3. Dva předvedené členy to dokážou.
Pro dělení 1 : 4 je jeden člen dostačující a nula členů nedává žádnou
informaci. Totéž platí, měří-li se nejmenší součet absolutních celočíselných
koeficientů po povoleném přičtení společného násobku
\(1+\rho+\rho^2+\rho^3+\rho^4=0\).

Toto není tvrzení o nejmenším přístroji H3, počtu fyzických referencí,
zápisových kontaktech ani spotřebě zařízení.

## 4. Důkaz nativních toků a period

Příprava má na dolním řádku CORR tvar
\((2\rho^k,0,-2\rho^k,0)\). V obou řádcích je CLK
\((-2,0,2,0)\); materiálové koleje v každé buňce jsou \((d,-d)\).

Dvě po sobě jdoucí připuštěné části C přesně posunou dolní řádek na
\((2\rho^{k+1},0,-2\rho^{k+1},0)\). Mezilehlý řádek má čtyři nenulová
slova \(\rho^k(1+\rho)\), \(\pm\rho^k(1-\rho)\) a jejich zápory.
Jsou lichá v \(\mathcal O/2\mathcal O\), kdežto CLK je sudé, takže
prostřední B odmítne.

Ve druhém řezu je zářivá poloviční mezera na vrcholech
\(f=\pm(1+\rho^e)\), \(e=k+1\). Její Hermitovské normy pro pět fází jsou

\[
4,\quad\Theta,\quad\Theta^{-1},\quad\Theta^{-1},\quad\Theta,
\qquad\Theta=h(J)=2-\varphi.
\]

Nativní podmínky B tedy dávají následující tabulku přímé větve:

| \(d\) | \(e=0\) | \(e=1\) | \(e=2\) | \(e=3\) | \(e=4\) |
|---|---:|---:|---:|---:|---:|
| \(1\) | 0 | 1 | 2 | 2 | 1 |
| \(J^2\) | 0 | 2 | 0 | 0 | 2 |
| \(J^{-2}\) | 0 | 0 | 1 | 1 | 0 |

Po aktivním B mají změněná slova odlišnou paritu od svých protějšků,
takže následující C odmítne právě dotčené kontakty. Zbylé kontakty nic
nemění. Reciproční B vrátí připravené pole, avšak strávilo se o jeden tik
víc. Tento tik převrátí bit následujícího připraveného řezu.

Označme \(a_d(e)=1\), je-li uvedená větev nenulová, jinak 0. Úplný
přechod mezi připravenými řezy je proto

\[
(k,p)\longmapsto(k+1,\ p\mathbin{\mathrm{xor}}a_d(k+1)),
\qquad \Delta t=2+a_d(k+1),\qquad
\Delta W_Q=5(−1)^p.
\]

Proudový člen plyne přímo ze změny \(q\) cílového slova: oba transporty
přenesou v součtu \(\pm(2+\varphi)\) Hermitovského účtu přes každou
hranu a \(\operatorname{Tr}(2+\varphi)/2=5\).

Za pět přechodů proběhne 4, 2 nebo 2 čekacích tiků. Obnoví se proto bit
a celá příprava za 14, 12 nebo 12 tiků. Dřívější úplný návrat je vyloučen:
mezilehlé čtyřvrcholové pole se liší od počátku, aktivní B mění materiál,
a na připravených řezech se odlišuje všech pět kořenových fází. Sečtení
pěti hodnot \(5(−1)^p\) dává všech šest řádků výše.

To je důkaz v přesně deklarované rodině. Výpočet kontroluje jeho konkrétní
předpoklady po každém nativním tiku, ne pouze pozorovaný návrat.

## 5. Proč společný koeficient funguje

Pro tři materiály je

\[
h(1)=1,\qquad h(J^2)=5-3\varphi,\qquad
h(J^{-2})=2+3\varphi.
\]

Z \(\varphi=-\rho-\rho^4\) a součtu pěti kořenů plyne

\[
J\varphi=\rho^3.
\]

Tedy

\[
J(h(J^2)-2)-\rho^3
=3J-4\rho^3,
\qquad
J(h(J^{-2})-2)-\rho^3=2\rho^3.
\]

Pro \(d=1\) je výraz \(-J-\rho^3=\rho^2+\rho^4\).
Stopová identita nyní dává tabulku v oddílu 1 a její znaménka se shodují
s menšími koeficienty v oddílu 3.

Stupeň 1 v \(h(d)\) je v této rodině polynomiálních koeficientů nejmenší
možný: koeficient nezávislý na materiálu nemůže při stejném \(k=0,p=0\)
určit kladný proud pro \(d=1\) a záporný proud pro \(d=J^2\).
Podobně samotná fáze a materiál bez počátečního bitu nestačí, protože
převrácení bitu obrací každý proud při stejném poli.

Pro zájem o přesné obnovení menších koeficientů platí ještě celočíselná
identita

\[
3JH(H-6)+\rho^3(5H^2-36H+16)=15\alpha_d,
\qquad H=h(d).
\]

Není potřebná pro rozlišení směru. Její ověření je v kódu zachováno.

## 6. Vlastní přepočet

`verify_phase.py` používá jinou reprezentaci než primární čtyřsouřadnicový
program. Pro \(a=\sum c_i\rho^i\) ukládá pět celých čísel

\[
v_i=5c_i-\sum_jc_j.
\]

Jejich součet je nula a všechny mají stejný zbytek modulo 5. Stopa je
\(v_0\), konjugace obrací pořadí indexů, násobení je kruhová konvoluce
s přesným dělením pěti. Každé dělení kontroluje bezezbytkovost.
Kladný účet je \(q(a)=\sum_i v_i^2/10\).

Program nepoužívá plovoucí čárku, zlomkovou knihovnu ani symbolický systém.
Nepřebírá žádnou funkci z původního programu. Obsahuje doslovnou definici
párového kontaktu, lokálního B, orientovaných párování, příprav a inverze.
Po každém řezu kontroluje všechny účty, místní kontinuitu, vratnost a proudy.
Obecná stopová identita má navíc kontrolní panel 3 125 celočíselných
koeficientových pětic, tedy 15 625 přesných jednotlivých odečtů.

Spuštění:

```bash
python3 verify_phase.py > RESULTS.json
python3 compare_source.py > COMPARISON.json
```

Druhý příkaz potřebuje připnutý původní `core.py` na relativní cestě
`../source/probes/P-H3-REFERENCE-CIRCULATION-2/core.py`. Po vlastním
přepočtu porovnává všech 380 celých nativních tiků. Není součástí důkazu
ani další nezávislou implementací.

### Přesný stav ověření

- **Přečteno:** připnuté `core.py`, `reference.py`, `README.md` a
  `PROOF-REFERENCE.md`; zadání obsahovalo známý výsledek pro \(J^2,p=0\).
- **Napsáno a spuštěno:** vlastní `verify_phase.py`, poté samostatné
  `compare_source.py`.
- **Přepočteno:** všech 30 příprav, 380 tiků, nejmenší úplné periody,
  všechny prostorové proudy, úplné účty, inverze, obě harmonické tabulky
  i společný koeficient.
- **Výsledek:** obě spuštění PASS, bez chybového výstupu.
- **Neověřeno tímto dílem:** autonomní čtečka, příprava aparátu, jeho
  paměť a konečný odečet, fyzikální interpretace a dvojí procesorová
  architektura. Pomocník stejné relace není vnější nezávislý oponent.

## 7. Původní zdroje

- [Připnutý hlavní rozbor](https://github.com/mathorn1973/twist-j/blob/1317209e2fa3a8165513d9910f866e9348dc09e6/probes/P-H3-REFERENCE-CIRCULATION-2/README.md).
- [Připnutá nativní definice H3](https://github.com/mathorn1973/twist-j/blob/1317209e2fa3a8165513d9910f866e9348dc09e6/probes/P-H3-REFERENCE-CIRCULATION-2/core.py).
- [Připnutý původní důkaz připravené rodiny](https://github.com/mathorn1973/twist-j/blob/1317209e2fa3a8165513d9910f866e9348dc09e6/probes/P-H3-REFERENCE-CIRCULATION-2/PROOF-REFERENCE.md).
