# Důkazová oponentura nové připravené rodiny F^312

**NON-CANONICAL · oponentura v téže výzkumné relaci · bez uzavření RF-READ-L1.**

## Verdikt

**Užší věta o nové přímo dodané přípravě obstojí.** Uvedený zdroj používá
skutečné celé H3 tiky, všech 32 slov a párovací bit. Společný čas 312,
přírůstky obou materiálových fází i účty 112/202/202 mají přesné
algebraické zdůvodnění. Nezjistil jsem chybějící rodinu původních
diagonálních vstupů ani chybu v uvedených účtech.

Pro správné znění jsou však závazné čtyři meze:

1. F^312 je společný radiační návrat pro vstupy `a=b=k`, nikoli pro
   všech 50 normálních fázových stavů `(a,b,p)`.
2. Ověřených 750 vstupů dokládá přičítání do každého obsazení paměti.
   Absolutní čtení 7 nebo 2 je odvozeno pouze pro její počáteční
   stav `(m,n)=(0,0)`.
3. Čísla 7 a 2 jsou matematickým harmonickým odečtem normalizovaných
   fází. Samostatný nativní čtecí kontakt či radiační výstup této
   hodnoty tím není dodán.
4. Jde o novou dodanou přípravu. Zbytkový zákaz přípravy změněných
   lichých CLK na původních adresách #2352 nadále platí.

## 1. Co jsem četl a přepočetl

Přečetl jsem celé `verify_reduced_return.py`, `verify_prepared_receiver.py`,
`native_h3_integer.py`, výsledné oba soubory JSON a zachovanou opravu
počtu odd-site B událostí. Nepřebírám opravovaný počet 26; správně jsou
dvě přímé události a dvě obnovy v každém záporném 24tikovém cyklu,
tedy `4*13=52` v okně 312.

Ručně jsem odvodil normální přechod, podmínky obou nových lichých
resonancí, společný návrat a účet všech slov. Vlastní aritmetikou
v bázi `(1,rho,rho²,rho³)` jsem navíc znovu spočítal h(c), q(c),
všechny tři úplné účty a pět různých čtecích podpisů.

Původních 750 úplných 312tikových běhů ani 3 750 kontrol normálního
přechodu jsem při této krátké oponentuře neopakoval. Jejich uložené
výstupy jsem četl a konfrontoval s důkazem. Koordinátor samostatně
hlásí jiný úplný přepočet; ten není vydáván za můj běh.

## 2. Normální přechod má správnou doménu a mechanismus

Normální CORR řádek má tvar

```text
(u,v,-u,-v),
u=rho^a+rho^b, v=rho^a-rho^b.
```

Přímo z C na středu a mezeře plyne

```text
p=0: (a,b) -> (a,b+1),
p=1: (a,b) -> (a+1,b).
```

Tento rozklad je jednoznačný: `rho^a=(u+v)/2`,
`rho^b=(u-v)/2`, přičemž všech pět kořenů je různých.

Na sudých vrcholech se parita radiačního páru shoduje právě tehdy,
když `a=b`. Následují původní resonanční tabulky tří materiálů.
Na lichých vrcholech je pevná reference

```text
c=2J+(1-rho)rho^4=(1,0,2,1) v bázi j.
```

Její parita odpovídá `rho^0+rho^4`. Součty dvou různých pátých kořenů
jsou ve F16 různé, proto lichá paritní podmínka nastane pouze pro
`(a,b)=(4,0)` nebo `(0,4)`. V prvním případě je půlená radiační
mezera přesně J; ve druhém `J+(1-rho)rho^4=rho+rho^4=-phi`.
Jejich normy jsou `Theta` a `Theta^-1`. Z toho vychází přesně tabulka:

| Nové a,b | d=1 | d=J² | d=J^-2 |
|---|---:|---:|---:|
| `(4,0)` | B1 | B2 | Odmítnutí |
| `(0,4)` | B2 | Odmítnutí | B1 |

Je-li B neaktivní, normální přechod trvá jeden tik a převrátí p.
Je-li aktivní, první B změní paritu radiačních pracovních slov.
Následující CORR a CLK kontakty je proto ponechají. Na materiálu
ovšem předem připravený protilehlý pár dovolí právě jednu rotaci:
při lichém B1 na sloupci x=1, při lichém B2 na x=3. Reciproký B
vrátí radiaci a ponechá tuto rotaci jako přírůstek m, respektive n.
Přechod trvá dva tiky a vrátí p. Sudé aktivní B fáze paměti nemění.

Na bezprostředním post-B řezu se změní materiálová norma na aktivním
místě. Nemůže tedy jít o jiný normální stav, který má předepsaný
normový profil. Uvedená délka jedna nebo dva je skutečný první návrat
do normálního oddílu.

## 3. Proč právě 312, a proč neplatí pro celou padesátku

Úplný rozklad redukovaného přechodu je:

| Rodina | Směr na diagonálních vstupech | Normálních kroků v cyklu | Nativních tiků | Přírůstek (m,n) |
|---|---|---:|---:|---|
| 1 | Kladný | 20 | 26 | `(2,0)` |
| 1 | Záporný | 20 | 26 | `(0,2)` |
| J² | Kladný | 10 | 12 | `(0,0)` |
| J² | Záporný | 20 | 24 | `(0,2)` |
| J^-2 | Kladný | 10 | 12 | `(0,0)` |
| J^-2 | Záporný | 20 | 24 | `(2,0)` |

Každý uvedený cyklus obsahuje přesně pět počátečních diagonálních
stavů. Pro každou rodinu je tak pokryto všech deset `(k,k,p)`.
Pětice v jednotlivých cyklech odpovídají přesně znaménkům původního
proudu #2352; nejde o extrapolaci z jediného k.

Proto

```text
lcm(26,12,24)=312.
```

Za 312 tiků se radiace a p vrátí, zatímco
`12*2=24=4 (mod5)` a `13*2=26=1 (mod5)` dají uvedené výsledné
přírůstky. Nejmenší úplné periody včetně paměti jsou 130 pro obě
větve d=1, 120 pro záporné větve ostatních rodin a 12 pro jejich
kladné větve. Nenulový fázový přírůstek vyžaduje pět normálních
cyklů k doslovnému návratu.

**Zbylé normální stavy nelze zahrnout do tvrzení o F^312.** U d=1
zbývá jeden desetitikový cyklus; u každé další rodiny dva. Neobsahují
žádný diagonální vstup. Mají nulový skalární proud; v některých je
Hermitovský proud nenulový.

Konkrétní protiklad příliš širokého tvrzení je `(a,b,p)=(0,2,0)`.
V libovolné materiálové rodině střídá rozdíly fází 2 a 3, takže žádná
ze sudých ani lichých resonancí nenastane. Každé dva tiky přidají
jednu k oběma fázím a p se vrátí. Perioda je deset; po 312 tikách je
stav `(1,3,0)`, nikoli `(0,2,0)`.

Číslo **3 750** ve výsledcích proto správně znamená audit úplného
jednokrokového redukovaného předpisu pro `3*50*25` normálních stavů.
Číslo **750** znamená audit F^312 pouze pro `3*10*25` diagonálních
příprav s libovolně obsazenou dvojicí pamětí. Tato dvě tvrzení se
nesmějí zaměnit.

## 4. Účet opravdu zahrnuje všech 32 slov

Na sudých sloupcích je osm materiálových slov s normou h(d).
Na x=1 přispívají obě řady dohromady `2(1+Theta)h(d)` a na x=3
`2(1+Theta^-1)h(d)`. Protože `Theta+Theta^-1=3`, je celý materiálový
příspěvek `18h(d)`.

Čtyři sudé CLK hodnoty ±2 přidávají 16 k H. Čtyři liché CLK hodnoty
±c přidávají `4h(c)`. Přesný přepočet dává

```text
h(c)=4-phi, q(c)=7.
```

CORR přidává 8; to platí i pro obecný normální řádek, protože
`2h(u)+2h(v)=8`. Všechna nulová slova jsou stále obsažena v úplném
32slotovém stavu. Celkem

```text
M=R=0,
H=40-4phi+18h(d),
Q=76+18q(d).
```

| d | h(d) | Úplné H | Úplné Q |
|---|---|---|---:|
| 1 | 1 | `58-4phi` | 112 |
| J² | `5-3phi` | `130-58phi` | 202 |
| J^-2 | `2+3phi` | `76+50phi` | 202 |

Obě paměťové fáze násobí celé materiálové sloupce jednotkami rho,
takže účet nezávisí na jejich obsazení. Zde žádná zásoba z účtu
nevypadla. Tato čísla ovšem neobsahují dosud nedodanou přípravu
nového pole z původního zdroje ani další nativní čtečku výsledku.

## 5. Co přesně znamená čtení 7 versus 2

Z prázdné paměti `(0,0)` vychází:

| Směr | Možné konečné (m,n) | `Tr(J rho^m)+Tr(rho^n)` |
|---|---|---:|
| Kladný | `(0,0)`, `(4,0)` | 7 |
| Záporný | `(0,1)`, `(0,4)`, `(1,0)` | 2 |

Obě hodnoty jsem přesně přepočetl. Vztah je společný všem třem
rodinám. Z aktuálních materiálových slov
`A=rho^m d`, `B=rho^n d` jej však matematický čteč získává jako

```text
Tr[d^-1 (J A+B)].
```

Inverze d je integrální, protože d je jednotka. To zajišťuje přesný
matematický odečet, ale nedokládá nativní realizaci jeho násobení,
součtu ani stopy. Samotné individuální normy materiálových slov
jsou vůči těmto fázím slepé. Ve zdejším izolovaném nosiči platí
sloupcová fázová souměrnost: změna počátečního m nebo n nemění
radiaci ani stráže B. Nový pevný materiálový odkaz může tuto
souměrnost porušit, musí však být součástí společně ověřené přípravy.

Pro libovolně obsazenou paměť je správným výstupem
`(m,n)->(m,n)+delta`, nikoli absolutní 7/2. Oba překlady jsou
bijekcemi celé F5², takže bez znalosti počátečního obsazení nebo
dalšího uchovaného odkazu nelze ze samotného konečného archivu
obecně určit, který přírůstek nastal. Vratná činnost na všech 25
obsazeních je hodnotný samostatný výsledek; nesmí se zaměnit
s bezpodmínečným čtením znaménka z neznámé obsazené paměti.

Záznam je přesný na deklarovaném návratovém řezu. Zařízení se dále
autonomně vyvíjí a konečný úplný návrat paměť obnoví. Z této
konstrukce neplyne navždy stabilní nově vzniklý záznam.

## 6. Doporučené znění užší věty

Na výslovně dodané nové rodině 750 úplných stavů, tvořené třemi
materiály, pěti diagonálními radiačními fázemi, oběma počátečními
bity a 25 obsazeními dvou materiálových fází, provede nezměněný
autonomní H3 za 312 tiků přesný překlad paměti uvedený v tabulce,
vrátí radiační část, sudý materiál a párovací bit a zachová úplné
účty. Z prázdné paměti harmonický matematický odečet 7/2 správně
klasifikuje znaménko proudu této nové rodiny, které souhlasí se
znaménkem odpovídajících původních třiceti označených vstupů.

**Tato věta nezahrnuje nativní přípravu z původního zdroje,
připojený nativní výstup čtení 7/2 ani obecné uzavření RF-READ-L1.**
