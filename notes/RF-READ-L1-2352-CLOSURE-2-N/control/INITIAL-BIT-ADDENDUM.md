# Dodatek: nezměněná čtečka Q34 při obou počátečních bitech

**NON-CANONICAL · L1 · 10. prosince 2026.**

Tento dodatek zachovává původní konstrukci i její výsledky beze změny.
Přidává nejprve samostatný test obou počátečních bitů do 30 tiků a poté
výslovně vyžádaný následný test opakovatelnosti do prvního úplného návratu,
se stropem 1000 tiků. Staré soubory ani první výstup nebyly přepsány.

## Výsledek

**Nezměněná příprava Q34 umožňuje společný odečet pro oba bity v desátém
tiku a sama se společně opakuje po 210 ticích.** Není však pravda, že
původní dvoutikový kód a perioda 30 platí pro oba bity.

Na pevném portu \(Y=\mathrm{CORR}(1,0)\) v čase 10 vzniká:

| Počáteční bit | \(k=r\) | \(k\ne r\) |
|---|---|---|
| \(p=0\) | \(-\rho\) | \(-\rho^4\) |
| \(p=1\) | \(-\rho\) | \(-\rho^2\) |

Proto je na všech 50 přípravách správné stejné čtení

\[
\boxed{k=r\quad\Longleftrightarrow\quad Y(10)=-\rho.}
\]

Jde o tři skutečná radiační slova se společnou významovou třídou pro
nerovnost. Není to doslovně stejný dvouslovný kód při obou bitech ani
pouhé prohození jeho dvou hodnot. Hodnoty vytváří samotný nativní F;
další nativní převod obou nerovnostních slov do jediné koncové paměťové
hodnoty zde sestrojen není.

## 1. První oddělený test: t=1 až 30

`verify_initial_bit.py` provedl všech 25 dvojic referenční a datové fáze
při každém počátečním bitu. Neměnil jediné počáteční slovo, pouze bit p.
Po celou dobu sledoval stejný příjemce CORR(1,0), všechna pole po C i B,
účty a úplný návrat.

Výsledky tohoto prvního testu jsou zachovány v `INITIAL-BIT-RESULTS.json`:

- Při p=1 má příjemce ve druhém tiku hodnotu −ρ pro všechny vstupy.
  Původní dvoutikové rozlišení tedy při změně bitu nefunguje.
- V okně 1 až 30 není jediný čas se stejnou doslovnou dvojicí slov pro
  oba bity ani s pouhým prohozením téže dvojice.
- Pro p=0 mají všechna připravená pole nejmenší úplnou periodu 30.
- Pro p=1 se pět rovnostních příprav vrátí za 30; dvacet nerovnostních
  se v tomto okně nevrátí. Tento první výstup správně ponechává jejich
  delší periodu jako neznámou.

Z uložených původních řad navíc plyne společné jednoslovné rozlišení
rovnosti v časech 10, 11, 12, 13 a 14. Nejčasnější je čas 10 uvedený
výše. Tato následná analýza starý výstup nezměnila.

### Konkrétní důvod, proč při p=1 nestačí kontrolovat paměť

Pro každou nerovnostní přípravu s p=1 se po 30 ticích příjemce vrátí
na −ρ, ale celý aparát ještě ne. Přesně dvě CLK souřadnice se liší od
počátku:

\[
\mathrm{CLK}(0,0)=J^2\ne2J,\qquad
\mathrm{CLK}(0,3)=1-\rho^2\ne0.
\]

Všechny ostatní souřadnice i bit jsou v tomto řezu původní. Zachování
celých účtů tedy neznamená doslovnou obnovu pomocných hodin. Tuto přesnou
podobu neúplného návratu ověřil i následný samostatný program.

## 2. Deklarovaný následný test: první úplný návrat, nejvýše 1000 tiků

Po vyhodnocení prvního testu byl výslovně zadán nový omezený průzkum
opakovatelnosti. `verify_initial_bit_return.py` znovu načetl a otisky
ověřil staré soubory. Poté vykonal každou z 50 příprav pouze do jejího
prvního úplného návratu, se stropem 1000. Žádné slovo, pravidlo ani
čtecí port se nezměnily.

| Počáteční bit | Vztah fází | Počet příprav | Nejmenší úplná perioda |
|---|---|---:|---:|
| 0 | \(k=r\) | 5 | 30 |
| 0 | \(k\ne r\) | 20 | 30 |
| 1 | \(k=r\) | 5 | 30 |
| 1 | \(k\ne r\) | 20 | 70 |

Všechna úplná pole i bity se vrátila. Nezůstal žádný případ neznámý
kvůli stropu. Celkem bylo provedeno **2300 nativních tiků**. Každý
zkontroloval úplné účty, obě řezy a inverzi původního kroku F.

Společný návratový násobek je

\[
\operatorname{lcm}(30,70)=210.
\]

Proto na všech 50 připravených stavech platí \(F^{210}E=E\), a stejný
čtecí výsledek vzniká samočinně v časech \(10+210n\). Tato opakovatelnost
plyne z úplných návratů, nikoli pouze z opakování jednoho čteného slova.
Zařízení se během běhu nezastavuje, nepřepíná port a nevkládá jednotlivé
kontakty.

## 3. Přesná hranice dodatku

Oba počáteční bity lze číst při společném pevném času, avšak s tříslovným
radiačním kódem a různými nejmenšími periodami. Záznam se při úplném
návratu opět obnoví na počáteční −ρ. Dodatek tedy nezavádí trvalý koncový
archiv a neopravňuje převzít dosavadní rozšíření Q48 jako čtečku tohoto
nového společného okna bez dalšího přepočtu.

**Čtečka Q34 a proudový rotor F³¹² nejsou tímto spojeny.** Jsou to dva
samostatné připravené přístroje. Společný násobek period není nativní
napojení jejich portů. Přenos skutečného rotorového výsledku do zdejšího
relativního materiálového vstupu, odpovídající pevná reference a společný
celý návrat zůstávají otevřené. RF-READ-L1 se tímto dodatkem neuzavírá.

## 4. Soubory a rozsah ověření

- `verify_initial_bit.py` a `INITIAL-BIT-RESULTS.json`: původní
  třicetitikový test, beze změny.
- `INITIAL-BIT-30-FROZEN.sha256`: otisky těchto dvou souborů před
  následným průzkumem.
- `verify_initial_bit_return.py` a `INITIAL-BIT-RETURN-RESULTS.json`:
  samostatný následný průzkum a analýza společného čtecího pravidla.
- `INITIAL-BIT-ADDITIONS.sha256`: otisky celého dodatku.

Jde o pokračování stejné relace, přesné celočíselné výpočty a jednu
architekturu. Důkaz nativních kontaktů se nemění; nové časové a periodické
výsledky jsou přesným konečným přepočtem celého deklarovaného panelu.
Po tomto testu nebyl zahájen další průzkum.
