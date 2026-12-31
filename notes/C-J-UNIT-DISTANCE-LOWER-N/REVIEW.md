# Týmová kontrola důkazu a opravy

26. prosince 2026 · NON-CANONICAL · bez změny vědecké autority.

Tři oddělení agenti stejného modelu kontrolovali (1) asymptotiku a ostrost,
(2) Erdősovu konstrukci a (3) základní důkaz a celočíselné výpočty.
Vstupní text měl SHA-256
`63377457d8e4bcb40f81282da546d00f22490e4a8043a54789038cc62f813112`.
Každý provedl vlastní odvození. Námitky byly poté předány ke křížové kontrole.
Jde o týmovou kontrolu v jedné relaci, ne o slepou, lidskou nebo externí
nezávislou oponenturu. Počet agentů sám o sobě nezakládá nezávislost.

## Verdikt

**Hlavní důkaz přijmout jako pracovní NON-CANONICAL výsledek po níže
provedených opravách.** Nebyla nalezena chyba v dolní mezi, počtu 810 směrů,
uniformní horní mezi ani ostrosti hlavní konstanty pro přesně uvedená okna.
Srovnání s Erdősem vyžadovalo podstatné doplnění.

| Kontrola | Výsledek a důvod |
|---|---|
| W(3,D)+U_D uvnitř W(4,D) | Platí v obou vnořeních; stupeň vnitřního bodu je přesně velikost U_D. |
| Neuspořádané hrany | Každá hrana je z vnitřního okna započtena nejvýše dvakrát; nejde o tvrzení o uzavřenosti vnitřních orientovaných výskytů na obrácení. |
| Dolní mez pro 341 | 405·511⁴ = 27 614 591 539 605. |
| Horní mez F(D) | Rozdělení prvočísel v log D/(log log D)³ je platné i pro velké mocniny malých prvočísel. |
| Uniformita | Pro velké D se použije monotonicita t/log t a n>D⁴; konečně mnoho malých D se pokryje jedním prahem pro n. |
| Ostrost | První prvočísla dávají log n ~ 4m log m a log(e/n)=m log 9+O(1), tedy limit (log 3)/2. |
| Klasická mřížka | Přesný počet posunů dává konstantu log 2; orientované počítání ji nemění. |
| Pevnost tělesa | Sama nižší konstantu nevynucuje: otočení zachová klasickou konstrukci v Q(i), algebraické podmřížky dávají log 2 i v Q(zeta_5). |

## Provedené opravy

1. První prvočísla nejsou nutnou podmínkou dosažení (log 3)/2. Jsou
   dostačující volbou; obecně stačí log D_m ~ m log m. Například každé druhé
   prvočíslo v řadě dává stejnou hlavní konstantu. PROOF §5.2 to nyní uvádí.
2. Čisté reálné přeměření může opustit Q(i), ale současné otočení dělením
   gaussovským číslem normy Q zachová těleso i vzdálenosti. PROOF §7.1 to
   nyní vysvětluje.
3. PROOF §7.2 přidává eta_p=pi_p sigma_2(pi_p), eta*conj(eta)=D.
   Podmřížka eta^(-1)O má v pevném okně Theta(D²) bodů a 10·4^m
   jednotkových směrů, a dosahuje log 2. Její index v D^(-1)O je D².
   Tento dodatek byl odvozen jedním oponentem a samostatně ověřen druhým.
4. Rozšíření konstanty (log 3)/2 na všechny konečné podmnožiny K není jen
   nedoložené: předchozí dodatek je vyvrací. Obecná mez n^(1+o(1)) pro
   všechny podmnožiny tím rozhodnuta není.

Oba matematičtí oponenti přečetli opravené §5.2 a §7.2 a potvrdili jejich
správnost; jejich poslední společná připomínka byla bod 4, také zapracovaný.
Žádný dřívější výsledek nebyl přeznačen na kanonický.

## Kontrola odlišným programem

Program `review_verify.py` neimportuje původní ověřovač. Řeší normovou rovnici
v reprezentaci K=Q(phi)+Q(phi)j a kontroluje výsledky pětimístnou cyklickou
konvolucí. Pro x=A+Bj je rovnice relativní normy N ekvivalentní

    (2A+(phi-1)B)^2 + (phi+2)B^2 = 4N.

Z B=(x-conj(x))/(j-conj(j)) v obou vnořeních plyne
|sigma(B)|<2 sqrt(N). Pro B=b0+b1 phi tak |b0|,|b1|<2 sqrt(N).
Úplná celočíselná mez v programu je 2(isqrt(N)+1). Každá kvadratická
odmocnina v Z[phi] se nalezne z přesné normy, stopy a paritních podmínek;
program zkouší obě znaménka normy odmocniny a zpětně ověří řešení.

Vyčerpávající počty U_D pro D=1,2,5,11,31,121,341 jsou
10,10,10,90,90,250,810. U_341 se shoduje jako celá množina s CSV, nikoli
pouze počtem. Malé okno znovu dává 301 vnitřních bodů, 891 vnějších bodů
a 3140 hran při přímém testu všech dvojic.

Přímo vychází eta=20+5j+4j³ a eta*conj(eta)=341. Úplný výčet
v*conj(v)=341 dává přesně 160 čitatelů. Směry v/eta jsou ověřenou
podmnožinou U_341 a poskytují konkrétní kontrolu nového srovnání.

Po přípravě veřejné kopie byl ověřen i rozdíl programů: v prvním se změnil
pouze popis spuštění a odstranila se metadata původu/prostředí; ve druhém
pouze cesta k CSV. CSV export byl dále sjednocen na konce řádků LF podle pravidel repozitáře. Aritmetika a testované množiny zůstaly stejné.

Tato kontrola nevyčísluje celé W(4,341), nedokazuje rozložení prvočísel
konečným během a nedává nezávislou fyzikální interpretaci.
