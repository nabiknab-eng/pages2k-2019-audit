"""Build the Czech audit with validation and CO2 analyses from the verified v2.0 release."""

from pathlib import Path
import sys


PAGE = Path("finalni_studie_v2/PAGES2k_2019_fyzikalni_a_statisticky_audit_v2.html")
SUMMARY = """<section id="strucne" aria-labelledby="strucne-nadpis">
<h2 id="strucne-nadpis">Dva výsledky auditu</h2>
<div class="provenance audit">
<p><strong>Teplotní graf.</strong> Z publikovaných výstupů autorů jsme znovu sestavili hlavní graf globální teploty (Figure 1a). Hodnoty se shodují v mezích zaokrouhlení. Tím ověřujeme sestavení grafu z výstupů původních metod, které již vycházejí z autorského výběru záznamů. <a href="#figure1">Jak jsme graf ověřili</a>.</p>
<p><strong>Růst stromů.</strong> V samostatném srovnání 95 lokalit při stejných pozorovaných věcích je průměrná normalizovaná úroveň šířek v letech 1951–2000 o 37,4 % vyšší než v letech 1801–1850. Nejprve šířky vztahujeme k vlastní referenci lokality, poté stejně vážíme společné věky a lokality. Procento počítáme až z poměru obou síťových úrovní. Není to teplotní změna ani růst uvnitř samotného období 1951–2000. Výsledek popisuje růst stromů ve zkoumaném souboru. Pro odhad teploty je třeba samostatně ověřit vztah růstu k teplotě. <a href="#age">Věkové srovnání a podrobné výsledky</a>.</p>
</div>
<p class="new-note">Úvod a popis výběru dat byly doplněny pro web. Archiv v2.0 ke stažení obsahuje původní znění, vstupy a výpočty.</p>
</section>"""

SCREENING = """<strong>Výběr dat: 692 záznamů ve výchozí databázi → 257 po regionálním teplotním výběru (R-FDR) → různé podmnožiny podle rekonstrukční metody.</strong> Databáze zahrnuje letokruhy i další nepřímé záznamy."""

CATALOGUE = """<p><strong>Podklad pro další ověření.</strong> Katalog <a href="https://essd.copernicus.org/articles/18/1185/2026/">DoD2k (2026)</a> propojuje pět zdrojových kolekcí záznamů za poslední dvě tisíciletí a identifikuje jejich překryvy. Nabízí širší soubor kandidátů pro budoucí test citlivosti na výběr dat. Výsledky tohoto auditu z něj nevycházejí.</p>"""


APPROVED_DETAILS = {
    "cteni": """<div class="provenance limit"><p><strong>Co měří letokruh.</strong> Šířka W je radiální přírůstek. Pro kruhový průřez platí ΔA = π[r² − (r − W)²] = 2πrW − πW²; stejná šířka při různém poloměru neznamená stejný přírůstek plochy ani biomasy. Ta závisí také na výšce, tvaru a hustotě dřeva i rozdělení uhlíku ve stromu.</p><p>V okolí určitého stavu lze místní odezvu schematicky linearizovat: ΔW ≈ a<sub>T</sub>ΔT + a<sub>V</sub>ΔV + a<sub>C</sub>ΔC + … + ε. Koeficienty pro teplotu, vodní podmínky a CO₂ nemusí být stálé v místě ani v čase. Z jedné změny šířky bez dalších vazeb nelze jednoznačně dopočítat více současně neznámých změn prostředí. Jde o ilustraci, nikoli o nový fitovaný model.</p></div>""",
    "figure1": """<details><summary>Co přesně propouští filtr?</summary><p>Pro ideální frekvenční odezvu použitého digitálního Butterworthova filtru řádu 2 po obou průchodech, mimo okraje záznamu, je amplitudový přenos A(P) = 1/{1 + [tan(π/P)/tan(π/62)]⁴}. Při periodě P = 62 let vychází A = 1/2. Naproti tomu aritmetický průměr L ročních hodnot má přenos |sin(πL/P)/[L sin(π/P)]|. Název filtru neurčuje nejkratší přeživší událost; u konečného záznamu záleží i na doplnění okrajů.</p></details>""",
    "age": """<div class="provenance audit"><p><strong>Přesný význam 37,4 %.</strong> Každou šířku dělíme vlastní referencí lokality r<sub>i</sub>: průměrem dostupných ročních mediánů za 1801–1900. Roční medián vyžaduje alespoň pět vzorků a reference 50 platných let. V každé lokalitě průměrujeme vzorky po společných přesných pozorovaných věcích a potom dáváme věkům i 95 lokalitám stejné váhy.</p><p>I<sub>i,p</sub> = (1/|A<sub>i</sub>|) Σ<sub>a∈Aᵢ</sub> (W̄<sub>i,a,p</sub>/r<sub>i</sub>); I<sub>p</sub> = (1/95)Σ<sub>i=1…95</sub>I<sub>i,p</sub>. Výsledek je 100 × (I<sub>1951–2000</sub>/I<sub>1801–1850</sub> − 1) = 100 × (1,4794183150/1,0764510263 − 1) = 37,4348 %. Jde o poměr agregovaných normalizovaných úrovní, nikoli o průměr procent jednotlivých stromů nebo poměr všech šířek sloučených v mm.</p></div>""",
    "ladder": """<p class="new-note">Kontrast K = (b₂ − b₁)/(|b₂| + |b₁|) je bezrozměrný, má znaménko rozdílu sklonů a leží mezi −1 a +1. Pro dva nulové sklony není definován. Při přechodu z poklesu na růst je K = +1 bez ohledu na velikost obou sklonů, proto jej čtěte spolu s b₁ a b₂.</p>""",
    "timing": """<p class="new-note">Pro pevnou síť lokalit, neměnné váhy a stejné úplné roky platí b(ΣwᵢIᵢ) = Σwᵢb(Iᵢ): OLS sklon průměru je váženým průměrem místních sklonů. Při proměnlivých vahách nebo lokalitách tato rovnost obecně neplatí. Percentil průměrného sklonu navíc není průměrem místních percentilů.</p>""",
}


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one editorial anchor: {old!r}")
    return text.replace(old, new, 1)


# Web addition. Source data in the v2.0 release are read only.
import csv
import math
import statistics

# Wahl & Ammann (2007), Table 1S, p. 63. Keep published precision.
NETWORKS = """1400–1449 0.414 0.018
1450–1499 0.483 0.010
1500–1599 0.487 0.006
1600–1699 0.643 0.004
1700–1729 0.688 0.00003
1730–1749 0.691 0.013
1750–1759 0.714 0.156
1760–1779 0.734 0.050
1780–1799 0.750 0.122
1800–1819 0.752 0.154
1820–1980 0.759 0.189"""


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def check_overlap(folder):
    trw = rows(folder / "inputs/TRW_AMA_audit_final.csv")
    assert len({r["TSid"] for r in trw}) == len(trw) == 354
    assert sum(r["published_R_FDR"] == "True" for r in trw) == 97
    assert sum(r["concordant_with_published"] == "True" for r in trw) == 353
    for row in trw:
        start, end, n = (int(row[k]) for k in ("screen_start", "screen_end", "n_overlap"))
        assert start == 1850 and end >= 1972 and n == end-start+1
        assert min(1915, end) - max(1881, start) + 1 == 35


def methods_table(folder):
    data = [r for r in rows(folder / "inputs/puvodni_mediany_1_2000.csv") if 1850 <= int(r["Year_CE"]) <= 2000]
    assert [int(r["Year_CE"]) for r in data] == list(range(1850, 2001))
    instrument = dict(line.split() for line in (folder / "inputs/had4_krig_ama_v2_0_0.txt").read_text().splitlines() if line.strip())
    target = [float(instrument[r["Year_CE"]]) for r in data]
    reference = rows(folder / "shoda_v_kalibraci_neni_validace.csv")
    assert [r["method"] for r in reference] == "CPS PCR M08 PAI OIE BHM DA".split()
    out = []
    for src in reference:
        method = src["method"]
        pred = [float(r[method]) for r in data]
        mp, mt = statistics.mean(pred), statistics.mean(target)
        a, b = [v-mp for v in pred], [v-mt for v in target]
        r = math.fsum(x*y for x,y in zip(a,b)) / math.sqrt(math.fsum(x*x for x in a)*math.fsum(y*y for y in b))
        baseline = slice(1961-1850, 1991-1850)
        ref_pred, ref_target = statistics.mean(pred[baseline]), statistics.mean(target[baseline])
        errors = [(p-ref_pred)-(t-ref_target) for p,t in zip(pred,target)]
        rmse = math.sqrt(statistics.mean(e**2 for e in errors))
        assert abs(max(map(abs,errors))-float(src["max_abs_difference_degC"])) < 1e-10
        assert abs(r - float(src["r_annual"])) < 1e-10
        assert abs(rmse - float(src["RMSE_degC"])) < 1e-10
        out.append(f'<tr><th scope="row">{method}</th><td>{r:.5f}</td><td>{r*r:.5f}</td><td>{rmse:.5f}</td></tr>'.replace(".", ","))
    return "\n".join(out)


def network_plot():
    chart = []
    for line in NETWORKS.splitlines():
        years, cal, test = line.split()
        lo, hi = 100*float(test), 100*float(cal)
        chart.append(f'<div class="vr-line"><span>{years}</span>'
                     f'<span class="vr-axis" aria-hidden="true"><i style="left:{lo:.3f}%;right:{100-hi:.3f}%"></i></span>'
                     f'<b>{cal.replace(".",",")}</b><b>{test.replace(".",",")}</b></div>')
    return "\n".join(chart)


VR_STYLE = """<style>
#overeni{scroll-margin:1rem}
#overeni h3{margin-top:2rem}
.vr-plot{max-width:870px;border-block:1px solid #b9c9cd;padding:1.1rem 0 .8rem;font-variant-numeric:tabular-nums;break-inside:avoid}
.vr-plot h4{font-size:1.07rem;margin:0 0 .45rem}
.vr-line{display:grid;grid-template-columns:6.7rem 1fr 6.3rem 6.3rem;gap:.9rem;align-items:center;font-size:.92rem;line-height:2.05}
.vr-line b{text-align:right;font-weight:600;color:#1c547c}
.vr-line b:last-child{color:#93451c}
.vr-axis{position:relative;height:100%;border-right:1px solid #d5dfe0;background:linear-gradient(to right,#d5dfe0 1px,transparent 1px) left/25% 100%}
.vr-axis i{position:absolute;height:2px;top:calc(50% - 1px);background:#99acb3}
.vr-axis i:before,.vr-axis i:after{content:"";position:absolute;top:-4px;height:10px;width:10px}
.vr-axis i:before{left:-5px;background:#a74d1d;transform:rotate(45deg);border-radius:1px}
.vr-axis i:after{right:-5px;background:#205e8a;border-radius:50%}
.vr-labels{display:flex;justify-content:space-between;font-size:.78rem;color:#495f69}
.vr-top{font-size:.84rem;line-height:1.4;padding:.55rem 0}
#overeni .vr-table{max-width:680px;min-width:0;font-variant-numeric:tabular-nums}
.vr-table caption{text-align:left;font-weight:650;margin-bottom:.6rem;font-size:1rem}
.vr-table td,.vr-table thead th:not(:first-child){text-align:right}
.vr-table tbody th{background:transparent}
#overeni li{max-width:83ch;margin-block:.6rem}
@media(max-width:640px){
.vr-line{grid-template-columns:4.7rem 1fr 3.9rem 4rem;gap:.34rem;font-size:.76rem;line-height:2.4}
.vr-top{font-size:.7rem;line-height:1.35}
.vr-labels span:nth-child(even){display:none}
.vr-axis i:before,.vr-axis i:after{width:7px;height:7px;top:-2.5px}
.vr-axis i:before{left:-3.5px}.vr-axis i:after{right:-3.5px}
.vr-table td,.vr-table th{padding:7px 4px;font-size:.78rem}
}
@media(max-width:420px){main{overflow-wrap:anywhere}.reading-map,.questions{grid-template-columns:minmax(0,1fr)}.reading-map>*,.questions>*{min-width:0}.vr-top b span{display:block}.vr-labels{font-size:.65rem}}
@media print{.vr-plot{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
</style>"""

VR_INTRO = """<p><strong>Jak dobře odhadujeme teplotu mimo kalibraci?</strong> Sedm metod může dát podobné křivky i proto, že vycházejí z překrývajících se dat. Při opakování výběru jsme zjistili, že u všech 354 letokruhových řad zasahuje výběr i do všech 35 let vyhrazených pro ověření (1881–1915). <a href="#overeni">Nová kapitola 9a ukazuje, co tento překryv znamená a jak jej otestovat.</a></p>
<p class="new-note"><a href="https://github.com/nabiknab-eng/pages2k-2019-audit/releases/tag/v2.0">Archiv v2.0</a> obsahuje původní text, data a výpočty. Postup doplnění je v <a href="#vr-postup">kapitole 9a</a>.</p>"""

VR_TEXT = """<section id="overeni" aria-labelledby="vr-title">
<h2 id="vr-title">9a. Obstojí rekonstrukce i mimo období, podle kterého vznikla?</h2>
<p>Pokud různé metody dávají podobnou „hokejku“, víme, že tento tvar přežívá změnu metody. Když však metody sdílejí část proxy řad, pravidla jejich výběru i cílovou teplotu, mohou se podobat také jejich chyby. Přísnější zkouškou je odhadnout teplotu v letech, jejichž měření neovlivnila ani výběr řad, ani nastavení modelu.</p>
<h3>Co ukázal spor o Mannovu rekonstrukci</h3>
<p>K práci Manna, Bradleyho a Hughese z roku 1998 (MBH98) se znovu vrátil <a href="https://mbh98.com/">projekt Ad Crucem</a>, který při rekonstrukci výpočtů využil model Claude. Statistická námitka je starší. <a href="https://climateaudit.org/2008/02/18/back-from-georgia-tech/">Steve McIntyre po přednášce na Georgia Tech v roce 2008</a> upozornil na slabou ověřovací korelaci u řady tehdejších rekonstrukcí. Jeden konkrétní případ můžeme porovnat přímo s čísly publikovanými autory, kteří metodu MBH98 obhajovali.</p>
<p>Wahl a Ammann rekonstruovali průměrnou teplotu severní polokoule. Pro síť používanou od roku 1400 kleslo <strong>r² z 0,414 v kalibraci na 0,018 při ověření</strong>. U stejné sítě přitom vyšla kladná hodnota RE = 0,48 a záporná CE = −0,215. Proč se výsledky liší?</p>
<figure class="vr-plot" aria-labelledby="vr-chart">
<h4 id="vr-chart">MBH98 podle Wahla a Ammanna · r² pro 11 různých sítí</h4>
<div class="vr-line vr-top"><strong>Období sítě</strong><div class="vr-labels" aria-hidden="true"><span>0</span><span>0,25</span><span>0,5</span><span>0,75</span><span>1</span></div><b><span>●</span> Kalibrace</b><b><span>◆</span> Ověření</b></div>
@PLOT@
<figcaption><strong>Jak číst graf.</strong> Letopočty vlevo určují, pro kterou část minulosti se daná sestava proxy používá. Všechny řádky mají stejnou kalibraci (1902–1980) a stejné ověření (1854–1901). Každá spojnice znázorňuje rozdíl obou r². Sítě se překrývají, takže jedenáct řádků nepředstavuje jedenáct nezávislých studií. Zdroj čísel je <a href="https://doi.org/10.1007/s10584-006-9105-7">Wahl a Ammann (2007), tab. 1S, s. 63</a>. Hodnota RE pochází z tab. 1 na s. 46.</figcaption>
</figure>
<p><strong>r²</strong> je zde druhá mocnina Pearsonovy korelace mezi odhadem a měřením ve vymezených letech. Zachycuje, jak těsně spolu obě řady lineárně souvisejí. Neodhalí stálý posun, změnu měřítka ani obrácení znaménka korelace. Proto je užitečné uvést i samotné r a chybu v °C.</p>
<p><strong>RE a CE</strong> porovnávají součet čtverců chyb rekonstrukce s chybou jednoduché předpovědi jedinou konstantou. U RE je touto konstantou průměr teplot v kalibraci, u CE průměr v ověřovacím období. Rekonstrukce tak může dobře zachytit rozdíl průměrů mezi dvěma obdobími a přitom špatně sledovat kolísání uvnitř druhého období. Právě zde se rozcházejí důrazy <a href="https://doi.org/10.1029/2004GL021750">McIntyra a McKitricka (2005, tab. 3)</a> a <a href="https://doi.org/10.1007/s10584-006-9105-7">Wahla a Ammanna (2007, obr. 1S)</a>.</p>
<h3>Kdy vzniká podezření na přeučení</h3>
<p>Výrazný propad r² mimo kalibraci je varováním. Model mohl přisoudit velkou váhu vztahům, které vznikly náhodou. U řad, kde sousední roky nesou podobnou informaci, bývá nezávislých pozorování méně, než napovídá počet let. Shoda několika delších výkyvů tak může ovlivnit celý odhad.</p>
<p>McIntyrova námitka se týká i kroku <em>po</em> výpočtu hlavních komponent letokruhů. Podle jeho výkladu lze krok pro rok 1400 popsat jako váženou kombinaci zhruba 22 vstupních řad. Při inverzní regresi se nejprve odhaduje odezva proxy na známou teplotu a z těchto vztahů se pak zpětně odvozuje teplota. Váhy proto mohou silně záviset na korelacích v kalibraci. Pokud se řady navzájem podobají jen málo, mohou tak získat váhu i náhodné shody. <a href="https://climateaudit.org/2006/07/04/benchmarking-from-vz-pseudoproxies/">Jeho pokus se simulovanými proxy</a> ilustruje toto riziko. Přesné váhy jsme zde znovu neodvozovali. Rozšíření rekonstrukce k roku 1000 patří až do <a href="https://doi.org/10.1029/1999GL900070">navazující práce z roku 1999</a>.</p>
<p>Nízké ověřovací r² může souviset také se slabým signálem, změnou vztahu mezi růstem a teplotou nebo s krátkým ověřovacím obdobím. Samo o sobě neurčí příčinu ani nevyloučí, že některé řady nesou informaci o pomalejších změnách.</p>
<h3 id="vr-pages">Co lze ověřit u PAGES2k 2019</h3>
<p>Pro každou ze sedmi metod jsme znovu porovnali roční medián rekonstrukcí s archivovanou instrumentální řadou. Všech 151 roků spadá do dlouhé kalibrace hlavního experimentu. Kalibrační r² vychází od 0,74386 do 0,99965. Ani téměř dokonalá shoda u M08 nám neříká, jak by metoda dopadla na dosud nepoužitých teplotách.</p>
<table class="vr-table"><caption>Hlavní výstupy R-FDR · kalibrace 1850–2000</caption>
<thead><tr><th scope="col">Metoda</th><th scope="col">r</th><th scope="col">r²</th><th scope="col">RMSE (°C)</th></tr></thead><tbody>
@METHODS@
</tbody></table>
<p><a href="#fig17">Doplňkový obr. 17c</a> popisuje jiný experiment. Autoři kalibrovali na letech 1916–1995 a pro roky 1881–1915 porovnali chyby plné sítě STD a vybrané sítě R-FDR. Uvádějí zlepšení po výběru. Z jejich RMSE samotné však ověřovací r² nelze dopočítat. K tomu potřebujeme párové roční odhady z této kratší kalibrace a odpovídající měření. V <a href="../finalni_studie/dostupnost_Fig17.json">prověřených souborech</a> jsme tyto výstupy nenašli. Vyříznutím stejných 35 let z hlavních řad bychom znovu měřili shodu uvnitř kalibrace.</p>
<div class="provenance audit"><p class="source-label">KONTROLA VÝBĚRU LETOKRUHOVÝCH ŘAD</p>
<p><strong>U všech 354 kandidátních řad zahrnuje interval výběru všech 35 ověřovacích let.</strong> V naší replice začíná každý interval rokem 1850 a nejkratší končí rokem 1972. Platí to i pro všech 97 řad ze zveřejněného výběru. Replika se s publikovaným seznamem shoduje v <a href="#screening">353 z 354 rozhodnutí</a>.</p>
<p>Jestliže se regionální teploty z let 1881–1915 podílely na rozhodování, které řady ponechat, mohly tím předem ovlivnit i následné ověření. Kontrola podílu falešných objevů (FDR) řeší množství statistických testů. Nezajišťuje časové oddělení výběru a ověření.</p></div>
<p><strong>Mez důkazu.</strong> Známe časové rozsahy naší repliky. Neznáme přesnou verzi výběru pro kratší experiment z roku 2019 ani dostupnost všech místních měření v každém roce. Regionální teplota a globální průměr jsou rozdílné, vzájemně související veličiny. Překryv proto ukazuje cestu, kterou mohlo vzniknout zkreslení. Neurčuje jeho velikost ani neprokazuje, že ověřovací r² u PAGES2k kleslo k nule.</p>
<h3>Jak oddělit přínos výběru od vlivu ověřovacích let</h3>
<ol><li><strong>Odložit roky 1881–1915 před prvním výběrem.</strong> Veškeré kroky využívající teplotu, včetně volby sezóny, výběru proxy, ladění a odhadu vah, provést jen v letech 1916–1995. U již kalibrovaných vstupů prověřit i jejich původ.</li>
<li><strong>Porovnat tři sítě při stejné kalibraci.</strong> Použít plnou STD, R-FDR vybranou jen v kalibraci a R-FDR vybranou v delším překryvu. První dvojice testuje přínos výběru. Rozdíl mezi oběma výběry ukáže citlivost na délku a polohu výběrového období. Vliv délky omezit také porovnáním stejně dlouhých oken, která se liší počtem zahrnutých ověřovacích let.</li>
<li><strong>Zveřejnit odhady po letech.</strong> Pro každou metodu uvést r, r², RMSE, RE a CE. Nejistotu posoudit na souvislých blocích let a celý postup zopakovat se simulovanými řadami se zachovanou časovou závislostí. Z 35 let nelze spolehlivě ověřit věrnost stoletých změn.</li></ol>
<details id="vr-postup"><summary>Data a postup výpočtu kapitoly 9a</summary>
<p><a href="../finalni_studie/inputs/puvodni_mediany_1_2000.csv">Původní roční mediány</a> párujeme podle roku s <a href="../finalni_studie/inputs/had4_krig_ama_v2_0_0.txt">archivovanou teplotní referencí</a> v letech 1850–2000 včetně. Obě řady vyjadřujeme jako odchylky od jejich vlastního průměru za roky 1961–1990. Tato volba ovlivňuje RMSE, zatímco korelaci ponechává beze změny. Pro každou metodu počítáme Pearsonovo r, jeho druhou mocninu a odmocninu průměru čtverců rozdílů ročních hodnot. Nepoužíváme vyhlazení ani další přizpůsobení. Výpočet r a RMSE kontrolujeme proti <a href="../finalni_studie/shoda_v_kalibraci_neni_validace.csv">původní diagnostice</a>.</p>
<p>V <a href="../finalni_studie/inputs/TRW_AMA_audit_final.csv">přehledu 354 řad TRW</a> kontrolujeme pro každý jedinečný identifikátor <code>TSid</code>, že <code>screen_start</code> ≤ 1881, <code>screen_end</code> ≥ 1915 a počet roků <code>n_overlap</code> odpovídá délce intervalu včetně obou mezí. Zvlášť počítáme řady s <code>published_R_FDR = True</code>. Výsledek se týká šířek letokruhů, nelze ho rozšířit na všech 692 proxy záznamů.</p>
<p>Graf vychází z čísel v publikované tabulce 1S. Historický kontext dokládá také <a href="https://www.climateaudit.info/pdf/gatech.ppt">McIntyrova přednáška na Georgia Tech (PPT, 2008)</a>. Výpočet pro web provádí <a href="https://github.com/nabiknab-eng/pages2k-2019-audit/blob/main/publish_editorial.py">publikační skript</a> po načtení dat z vydání v2.0.</p></details>
<p class="new-note"><a href="#strucne">Zpět k úvodu</a> · <a href="#screening">Pokračovat ke kontrole výběru R-FDR</a></p>
</section>"""


def add_verification(html, site):
    folder = site / "finalni_studie"
    check_overlap(folder)
    section = VR_TEXT.replace("@PLOT@", network_plot()).replace("@METHODS@", methods_table(folder))
    html = replace_once(html, "Dva výsledky auditu", "Hlavní výsledky auditu")
    html = replace_once(html, "</head>", VR_STYLE + "</head>")
    html = replace_once(html, ", stav k 15. září 2026.", ". Původní výpočty k 15. září 2026, webové doplnění k 1. lednu 2027.")
    html = replace_once(html, '<p class="new-note">Úvod a popis výběru dat byly doplněny pro web. Archiv v2.0 ke stažení obsahuje původní znění, vstupy a výpočty.</p>', VR_INTRO)
    html = replace_once(html, '<a href="#screening">10. Screening</a>', '<a href="#overeni">9a. Kalibrace a ověření</a> · <a href="#screening">10. Screening</a>')
    html = replace_once(html, '<section id="screening">', section + '\n<section id="screening">')
    html = replace_once(html, 'C: původní regionální screening využívá širší instrumentální překryv', 'C: v replice výběru TRW pokrývá všech 354 intervalů celé ověřovací období')
    html = replace_once(html, 'Metodická podmíněnost; velikost dopadu na RMSE neurčena', 'Dopad na RMSE a ověřovací r² zůstává neznámý. <a href="#overeni">Podrobnosti v kap. 9a</a>')
    return html


# Annual global historical CO2, 1801–2000. Nicholls & Lewis (2021), RCMIP
# v5.1.0, https://doi.org/10.5281/zenodo.4589756, CC BY-SA 4.0.
# Extract and aggregation of these data remain under CC BY-SA 4.0.
# Source: rcmip-concentrations-annual-means-v5-1-0.csv, historical, World,
# Atmospheric Concentrations|CO2, ppm. MD5 0d82c3c3cdd4dd632b2bb9449a5c315f.
CO2_YEARLY = """280.9189987182617 280.9939956665039 281.07299550374347 281.15699768066406 281.23399607340497 281.32200113932294 281.40900166829425 281.4959996541341 281.56599680582684 281.6480026245117
281.71799723307294 281.7899983723958 281.8580017089844 281.9310048421224 281.9919967651367 282.0590006510417 282.1270014444987 282.1999994913737 282.27200571695965 282.3460006713867
282.4150034586589 282.4769999186198 282.54000091552734 282.6179962158203 282.6759999593099 282.6929982503255 282.69299570719403 282.708002726237 282.76099650065106 282.8249994913737
282.8909962972005 282.9219970703125 282.96599833170575 283.0279998779297 283.08599853515625 283.1489995320638 283.19800059000653 283.2530034383138 283.3109995524089 283.38200124104816
283.46699778238934 283.5279998779297 283.56600189208984 283.60899861653644 283.72499593098956 283.8470001220703 283.9359995524089 284.0679982503255 284.20699818929035 284.3169987996419
284.4510040283203 284.59800211588544 284.7309977213542 284.8459981282552 284.9409993489583 285.04899342854816 285.20399983723956 285.3690007527669 285.5449956258138 285.73899332682294
285.9330012003581 286.1000010172526 286.271001180013 286.44200134277344 286.6139958699544 286.78099822998047 286.9550018310547 287.10500081380206 287.2249984741211 287.3549982706706
287.4940007527669 287.66399637858075 287.86000061035156 288.0609995524089 288.29100290934247 288.5199966430664 288.7520014444987 288.9930013020833 289.2210006713867 289.4699986775716
289.7369969685872 290.0190022786458 290.26300048828125 290.5119984944661 290.7969970703125 291.09999593098956 291.4139989217122 291.76300048828125 292.1130015055339 292.45799763997394
292.8159993489583 293.16699981689453 293.4769999186198 293.7909978230794 294.0789972941081 294.36499786376953 294.64599863688153 294.95399983723956 295.2999979654948 295.6749954223633
296.0069986979167 296.3249994913737 296.65399678548175 296.95399475097656 297.28899637858075 297.66199747721356 298.0979944864909 298.5179901123047 298.93599192301434 299.37699635823566
299.82899220784503 300.3529917399089 300.9099934895833 301.4189910888672 301.9369888305664 302.48498789469403 303.01098887125653 303.44898732503253 303.8139877319336 304.24598693847656
304.59998830159503 304.9449818929036 305.27098337809247 305.62998453776044 305.81298065185547 305.9539845784505 306.17698669433594 306.3289794921875 306.49498748779297 306.6199773152669
306.82198333740234 307.09297943115234 307.40198008219403 307.7849833170573 308.2269795735677 309.01197306315106 309.7639745076497 310.2939758300781 310.8509750366211 311.35697682698566
311.81097412109375 312.17197672526044 312.3899790445964 312.41297149658203 312.38497670491535 312.38997141520184 312.48597208658856 312.5209681193034 312.63197072347003 312.8209762573242
313.01397196451825 313.3419774373372 313.72996775309247 314.09496815999347 314.4149703979492 314.6979675292969 314.9919611612956 315.344965616862 315.8069661458333 316.62496693929035
317.29896291097003 318.0439631144206 318.64996337890625 319.3329620361328 319.81596120198566 320.8799565633138 321.4799575805664 322.3889567057292 323.25095621744794 324.78295644124347
325.3999557495117 327.3489532470703 329.90895080566406 330.7559534708659 330.8269551595052 331.5449498494466 333.3529459635417 335.00994873046875 336.60494740804035 338.70494588216144
340.05894978841144 340.64394124348956 342.26594797770184 344.00794728597003 345.4589538574219 346.90294647216797 348.77494557698566 351.2759323120117 352.89392344156903 354.07293192545575
355.35293833414715 356.22894795735675 356.92495981852215 358.2539596557617 360.2389551798503 362.00496164957684 363.25195566813153 365.9329554239909 367.84497833251953 369.1249745686849"""
GROUPS_CO2 = ('ALL','R_FDR','PAGES2k_NON_R_FDR','OUTSIDE_PAGES2k')
LABELS_CO2 = ('Všech 95','R-FDR · 18','Bez R-FDR · 50','Mimo síť · 27')
PERIODS_CO2 = ('1801–1850','1851–1900','1901–1950','1951–2000')


def cz(value, places=2, sign=False):
    return format(value, ('+' if sign and abs(value)>1e-8 else '') + '.'+str(places)+'f').replace('.', ',').replace('-', '−')


def carbon_stats(site):
    inp = site / 'finalni_studie' / 'inputs'
    source = rows(inp / 'phase2_exact_age_period_composite.csv')
    check = [row for row in rows(inp / 'stejny_vek_a_lokality_zmena_pct.csv') if row['faze']=='2']
    ppm = list(map(float, CO2_YEARLY.split()))
    assert len(ppm)==200 and all(260 < p < 400 for p in ppm)
    means = [statistics.mean(ppm[i:i+50]) for i in range(0,200,50)]
    indices, growth, members = [], [], []
    for group,n in zip(GROUPS_CO2,(95,18,50,27)):
        r = sorted((v for v in source if v['network']==group), key=lambda x:int(x['start']))
        assert [x['start']+'–'+x['end'] for x in r]==list(PERIODS_CO2)
        ids = set(r[0]['sites'].split(';'))
        assert len(ids)==n and all(int(x['n_sites'])==n and set(x['sites'].split(';'))==ids for x in r)
        a = [float(x['index']) for x in r]
        g = [100*(t/a[0]-1) for t in a]
        expected, = [float(x['zmena_pct']) for x in check if int(x['n_lokalit'])==n]
        assert abs(g[-1]-expected)<1e-9
        indices.append(a)
        growth.append(g)
        members.append(ids)
    assert members[0]==set.union(*members[1:]) and len(members[0])==sum(map(len,members[1:]))
    for j in range(4):
        assert abs(sum(len(members[k])*indices[k][j] for k in (1,2,3))/95 - indices[0][j]) < 1e-10
    return ppm, means, indices, growth


def co2_plot(ppm,means,growth):
    # The upper graph uses annual points. Lower panels have four period means only.
    axis = ''.join(f'<path d="M38 {v}H604" stroke="#d7e1e4"/><text x="32" y="{v+4}" text-anchor="end">{val}</text>'
                   for val,v in [(280,126),(310,90),(340,54),(370,18)])
    line = ' '.join(f'{38+566*(i+.5)/200:.2f},{126-(v-280)*1.2:.2f}' for i,v in enumerate(ppm))
    splits = ''.join(f'<path d="M{x} 8V136" stroke="#a9b6bd" stroke-dasharray="3 4"/>' for x in (179.5,321,462.5))
    labels = ''.join(f'<text x="{108.75+141.5*i}" y="154" text-anchor="middle">{p}</text>' for i,p in enumerate(PERIODS_CO2))
    marks = ''.join(f'<path d="M{40+i*141.5} {126-(v-280)*1.2:.2f}h137" stroke="#965023" stroke-width="2.5"/>' for i,v in enumerate(means))
    top = f'''<div class="co2-time"><strong>Atmosférický CO₂ (ppm)</strong>
    <div class="co2-key"><span>Roční koncentrace</span> <span>Průměr za 50 let</span></div>
    <svg viewBox="0 0 620 164" role="img" aria-label="Roční globální CO₂ v letech 1801 až 2000 stoupá z přibližně 281 na 369 ppm. Padesátileté průměry jsou v tabulce.">
    {axis}{splits}<polyline points="{line}" fill="none" stroke="#1b5979" stroke-width="2.5"/>{marks}{labels}</svg></div>'''
    header = '<div class="co2-row co2-head"><b>Období</b><b>Všech 95</b><b>R-FDR · 18</b><b>Bez R-FDR · 50</b></div>'
    lines = []
    for i,period in enumerate(PERIODS_CO2):
        cells = ''.join(f'<div><span>{cz(g[i],1,True)} %</span><i style="width:{g[i]*100/65:.4f}%"></i></div>' for g in growth[:3])
        lines.append(f'<div class="co2-row"><span>{period}</span>{cells}</div>')
    return top + '<h4>Šířka letokruhů při stejných věcích · změna proti prvnímu období</h4>' + header + ''.join(lines)


def carbon_section(site):
    ppm, means, indices, growth = carbon_stats(site)
    last = [g[-1] for g in growth]
    section = CARBON
    summary = []
    stages = []
    scenario = []
    for j, period in enumerate(PERIODS_CO2):
        body = ''.join(f'<td>{cz(a[j],4)}</td>' for a in indices)
        summary.append(f'<tr><th scope="row">{period}</th><td>{cz(means[j])}</td>{body}</tr>')
        stages.append([period,means[j]] + [a[j] for a in indices] + [g[j] for g in growth])
    for step in range(0,41,5):
        rem = [(100+x)/(1+step/100)-100 for x in last]
        body = ''.join(f'<td>{cz(v,2,True)} %</td>' for v in rem)
        scenario.append(f'<tr><th scope="row">{step} %</th>{body}</tr>')
    for tag, value in {
        '@HISTORY@':co2_plot(ppm,means,growth), '@SUMMARY@':''.join(summary),
        '@SCENARIOS@':''.join(scenario), '@BASE@':','.join(str(v) for v in last),
        '@GAP@':cz(last[1]-last[2]), '@RATIO@':cz(100*((100+last[1])/(100+last[2])-1)),
        '@DIFF@':cz(means[-1]-means[0]), '@PERCENT@':cz(100*(means[-1]/means[0]-1))
    }.items():
        section=replace_once(section,tag,value)
    for k in range(4):
        section=replace_once(section, '@G'+str(k)+'@',cz(last[k]))
    import csv
    out = (site/PAGE).parent
    with (out/'co2_1801_2000.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['year','CO2_ppm_RCMIP_v5.1.0'])
        writer.writerows(zip(range(1801,2001),ppm))
    with (out/'co2_obdobi.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['period','CO2_ppm']+[g+'_index' for g in GROUPS_CO2]+[g+'_change_percent' for g in GROUPS_CO2])
        writer.writerows(stages)
    with (out/'co2_scenare.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['hypothetical_effect_percent']+[g+'_residual_percent' for g in GROUPS_CO2])
        for f_pct in range(41):
            writer.writerow([f_pct]+[100*((1+x/100)/(1+f_pct/100)-1) for x in last])
    return section


CO_STYLE="""<style>
#co2{scroll-margin:1rem}
#co2 h3{margin-top:2rem}
#co2 .co2-figure{max-width:835px;border-block:1px solid #c1d0d5;padding:1.2rem 0;break-inside:avoid}
.co2-time{max-width:770px}
.co2-time svg{width:100%;display:block;font:13px system-ui;fill:#3b4e56;margin-top:.25rem}
.co2-key{display:flex;flex-wrap:wrap;gap:4px 18px;font-size:.86rem;color:#364f5c;margin-top:.4rem}
.co2-key span:before{content:"";display:inline-block;width:24px;border-top:3px solid #1b5979;vertical-align:middle;margin-right:.45rem}
.co2-key span+span:before{border-color:#965023}
.co2-figure h4{margin:1rem 0 .4rem}
.co2-row{display:grid;grid-template-columns:6rem repeat(3,minmax(0,1fr));gap:1rem;align-items:center;font-size:.89rem;font-variant-numeric:tabular-nums;padding:.45rem 0;border-bottom:1px solid #dde5e6}
.co2-row div{background:linear-gradient(to top,#edf2f2 6px,transparent 6px)}
.co2-row i{display:block;height:6px;background:#486172}
.co2-row div:nth-child(3) i{background:#207363}
.co2-row div:nth-child(4) i{background:#946028}
#co2 table{max-width:840px;font-variant-numeric:tabular-nums;min-width:0}
#co2 caption{text-align:left;font-size:1rem;font-weight:650;margin-bottom:.65rem}
#co2 th,#co2 td{text-align:right}
#co2 th:first-child{text-align:left}
#co2 tbody th{background:transparent}
.co2-lab{max-width:800px;background:#f2f7f6;border-left:3px solid #267265;padding:1rem 1.2rem;margin:1.5rem 0;font-variant-numeric:tabular-nums}
.co2-lab input{width:100%;margin:1rem 0;accent-color:#216b5c;cursor:pointer}
.co2-lab output{font-weight:700;color:#1b6456;white-space:nowrap}.co2-lab label{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.co2-lab p{margin:0 0 .55rem}
.co2-read{display:grid;grid-template-columns:repeat(4,1fr);gap:.6rem;font-size:.88rem}
.co2-read b{display:block;font-size:1.3rem;color:#20564e;white-space:nowrap}
#co2 .co2-formula{font:1.1rem/1.6 Georgia,serif;background:#f3f6f7;padding:.7rem 1rem;max-width:770px;overflow-wrap:anywhere}
#co2 .co2-formula sub{font-size:.77em}
#co2 details{overflow-wrap:anywhere}
@media(max-width:650px){.co2-row{grid-template-columns:4.7rem repeat(3,minmax(0,1fr));gap:.38rem;font-size:.75rem;line-height:1.45}.co2-head{align-items:end}.co2-time svg{font-size:20px}.co2-read{grid-template-columns:1fr 1fr}.co2-lab{padding:.75rem}.co2-read b{font-size:1.05rem}#co2 td,#co2 th{font-size:.76rem;padding:.5rem .3rem}#co2 .co2-numeric{min-width:490px}#co2 .co2-scenarios{min-width:410px}}
@media print{.co2-lab{display:none}.co2-figure{-webkit-print-color-adjust:exact;print-color-adjust:exact}#co2 .table-scroll{overflow:visible}}
</style>"""

CARBON = """<section id="co2" aria-labelledby="co2-title">
<h2 id="co2-title">12a. Jak může rostoucí koncentrace CO₂ ovlivnit šířku letokruhů?</h2>
<p>U stromů stejného pozorovaného věku jsme zjistili na 95 lokalitách o <strong>@G0@ % vyšší průměrnou normalizovanou šířku</strong> v letech 1951–2000 oproti letům 1801–1850. Mezi stejnými obdobími se průměrná koncentrace CO₂ v atmosféře zvýšila o @DIFF@ ppm (@PERCENT@ %). Jak velkou část změny šířek lze připsat přímo CO₂?</p>
<p>Obě procenta mají různé základy. K jejich propojení potřebujeme znát odezvu dřevin na dané zvýšení koncentrace. Z dostupných šířek ji samostatně neurčíme. Můžeme však ověřit, jak silná by taková odezva musela být, aby změnila výklad výsledku.</p>
<h3>Co se podařilo změřit nebo odhadnout</h3>
<p><strong>Fotosyntéza listů.</strong> <a href="https://doi.org/10.1126/sciadv.aem9401">Haagsma a kol. (Science Advances, 18. prosince 2026)</a> spojili izotopy uhlíku v letokruzích 140 druhů dřevin s klimatickými daty a modelem fotosyntézy. Za období 1901–2014 odhadli zvýšení fotosyntézy na jednotku listové plochy o 25 %. Model CLM5 v jejich srovnání udával pokles o 3 %. Výsledky naznačují, že tento model může dlouhodobou odezvu fotosyntézy podhodnocovat. Strom může získaný uhlík využít také na růst kořenů, tvorbu zásob nebo dýchání.</p>
<p><strong>Přírůstek dřeva.</strong> V pokusu BIFoR FACE v anglickém dubovém lese zvýšili výzkumníci koncentraci CO₂ s cílem dosáhnout 150 ppm nad okolním vzduchem. U přibližně 180letých dubů vyšel za sedm let 2017–2023 po zohlednění počátečních rozdílů mezi plochami přírůstek suché dřevní hmoty na strom o <strong>9,8 % vyšší</strong> než na kontrolních plochách. Šlo o jinou dávku CO₂, délku expozice i veličinu, než jaké porovnáváme v auditu. <a href="https://doi.org/10.1038/s41558-024-02090-3">Norby a kol. (2024), obr. 2</a>.</p>
<p><strong>Šířka letokruhu.</strong> <a href="https://doi.org/10.1038/ngeo2313">Van der Sleen a kol. (2015)</a> u studovaných tropických stromů zjistili vyšší účinnost využití vody, ale v šířkách letokruhů nezjistili souběžné zrychlení růstu. Přenos výsledku mezi lokalitami vyžaduje údaje o druzích, vláze, živinách a stavbě porostu. Ani 25 %, ani 9,8 % proto nepoužíváme jako korekci našich šířek.</p>
<h3>Stejná období, různé skupiny stromů</h3>
<figure class="co2-figure" aria-labelledby="co2-figcap">
@HISTORY@
<figcaption id="co2-figcap"><strong>Vývoj koncentrace a růstových indexů v letech 1801–2000.</strong> Nahoře je globální roční řada CO₂ z RCMIP a její čtyři průměry. Dole má každý sloupec stejné měřítko od 0 do 65 %. Základem je vždy vlastní úroveň skupiny v letech 1801–1850. Šířky jsou k dispozici jako průměry čtyř období při stejných pozorovaných věcích. Mezi nimi žádné roční hodnoty nedopočítáváme.</figcaption>
</figure>
<div class="table-scroll" tabindex="0" role="region" aria-label="Koncentrace a růstové indexy"><table class="co2-numeric"><caption>Průměrný CO₂ a bezrozměrné indexy šířky podle skupiny</caption><thead><tr><th scope="col">Období</th><th scope="col">CO₂ (ppm)</th><th scope="col">Všech 95</th><th scope="col">R-FDR · 18</th><th scope="col">Bez R-FDR · 50</th><th scope="col">Mimo síť · 27</th></tr></thead><tbody>@SUMMARY@</tbody></table></div>
<p>Z 95 lokalit splňujících podmínky <a href="#age">věkového srovnání</a> patří 68 do letokruhové sítě PAGES2k. Z nich 18 prošlo výběrem R-FDR a 50 zůstalo mimo něj. Dalších 27 lokalit je mimo tuto síť PAGES2k. U nich vychází změna +@G3@ %. Přiřazení všech 77 ostatních lokalit do jedné skupiny by smísilo dva různé výběry.</p>
<div class="provenance audit"><p class="source-label">VÝSLEDEK UVNITŘ SÍTĚ PAGES2k</p>
<p>V letech 1851–1900 si byly změny oproti prvnímu období ještě blízké. U vybraných lokalit činily +16,47 % a u ostatních lokalit PAGES2k +15,40 %. V letech 1951–2000 činily <strong>+@G1@ % oproti +@G2@ %</strong>. Rozdíl dosáhl @GAP@ procentního bodu.</p>
<p>Skupiny jsme vytvořili podle členství v síti. Mohou se lišit i druhy stromů, geografickou polohou a dostupností vody. Hodnoty popisují změny v těchto konkrétních skupinách. Rozdíl sám neurčuje, kolik způsobila teplota, CO₂ nebo výběr podle korelace.</p></div>
<h3 id="co2-test">Jak silný účinek CO₂ by změnil závěr?</h3>
<p>Označme poměr pozdní a časné úrovně šířek jako 1 + G. Zkusme předpoklad, že přímý účinek CO₂ tento poměr násobí faktorem 1 + f. Zbývající relativní změnu R vypočteme podle vzorce</p>
<p class="co2-formula">R = (1 + G) / (1 + f) − 1</p>
<p>Do vzorce dosazujeme podíly. Například pro růst šířek vlivem CO₂ o 10 % dosadíme f = 0,10. Pro celou síť zbývá 1,374348 / 1,10 − 1 = <strong>24,94 %</strong>. Výsledek stále zahrnuje všechny ostatní vlivy i chyby měření. Skutečné působení CO₂ může záviset na teplotě a suchu, takže předpoklad samostatného násobku je zjednodušení.</p>
<div class="co2-lab" id="co2-lab" hidden data-growth="@BASE@">
<p><label for="co2-f"><strong>Předpokládané zvýšení šířky vlivem CO₂</strong><output id="co2-fvalue" for="co2-f">0 %</output></label></p>
<input id="co2-f" type="range" min="0" max="40" step="1" value="0" aria-describedby="co2-hint">
<p id="co2-hint" class="new-note">Posuvník mění předpoklad pro všechny skupiny stejně. Rozsah 0–40 % slouží k vyzkoušení scénářů. Pravděpodobnost jednotlivých hodnot neznáme.</p>
<p><strong>Zbývající změna šířek</strong></p><div class="co2-read" aria-live="polite">
<span>Všech 95<b></b></span><span>R-FDR · 18<b></b></span><span>Bez R-FDR · 50<b></b></span><span>Mimo síť · 27<b></b></span></div></div>
<script>
(function(){
const box=document.getElementById('co2-lab'), slider=document.getElementById('co2-f'), numbers=box.querySelectorAll('.co2-read b');
const g=box.dataset.growth.split(',').map(Number);
function update(){
const pct=Number(slider.value);
document.getElementById('co2-fvalue').textContent=pct+' %';
slider.setAttribute('aria-valuetext',pct+' procent');
numbers.forEach((b,i)=>{const residual=100*((100+g[i])/(100+pct)-1);b.textContent=(residual>0?'+':'')+residual.toFixed(2).replace('.',',').replace('-','−')+' %';});
}
slider.addEventListener('input',update);update();box.hidden=false;
})();
</script>
<div class="table-scroll" tabindex="0" role="region" aria-label="Scénáře přímého účinku CO₂"><table class="co2-scenarios"><caption>Zbývající změna oproti rokům 1801–1850 při stejném účinku ve všech skupinách</caption><thead><tr><th scope="col">Účinek f</th><th scope="col">Všech 95</th><th scope="col">R-FDR · 18</th><th scope="col">Bez R-FDR · 50</th><th scope="col">Mimo síť · 27</th></tr></thead><tbody>@SCENARIOS@</tbody></table></div>
<p><strong>Co by vysvětlil stejný účinek ve všech skupinách?</strong> Při f = 37,4348 % by u celého souboru zůstal po zaokrouhlení nulový rozdíl. Rozdíl mezi skupinami by přetrval. Stejný násobek se totiž v poměru jejich růstových faktorů vykrátí. Aby po jeho odstranění vyšly oběma skupinám PAGES2k stejné změny, musel by být faktor (1 + f) u vybraných lokalit o @RATIO@ % vyšší než u nevybraných. Tato podmínka vychází z poměru 1,606829 / 1,347831. Skutečnou velikost účinku v žádné skupině z ní nezjistíme.</p>
<h3>Kdy se vliv CO₂ může promítnout do teplotní kalibrace?</h3>
<p>Uvažujme místní model, v němž W označuje index šířky, T teplotu, C koncentraci CO₂, C₀ pevnou referenci a M vláhovou veličinu. Člen s CO₂ popisuje přímou fyziologickou odezvu při dané teplotě a vláze.</p>
<p class="co2-formula">W = α + β<sub>T</sub>T + β<sub>C</sub> ln(C/C₀) + β<sub>M</sub>M + ε</p>
<p>Co se stane, když z modelu vypustíme CO₂? Označme T* a L* zbytky po lineárním odstranění konstanty a M z teploty a z L = ln(C/C₀). Při běžném předpokladu nekorelovanosti chyby s vysvětlujícími proměnnými má populační koeficient teploty ve zkráceném modelu hodnotu</p>
<p class="co2-formula">β<sub>T, zkrácený</sub> = β<sub>T</sub> + β<sub>C</sub> · Cov(T*, L*) / Var(T*)</p>
<p>Jestliže CO₂ růst podporuje a obě očištěné řady spolu kladně kovariují, odhadovaná citlivost šířky na teplotu se zvýší. Při výběru podle korelace s teplotou by tak mohla projít i řada, u níž část shody vznikla společným trendem. Proto je důležité <a href="#overeni">oddělit výběr od ověření</a>.</p>
<div class="provenance limit"><p class="source-label">HRANICE ZÁVĚRU</p><p>Vzorec popisuje regresi šířky na teplotu. Při rekonstrukci se z proxy odhaduje teplota a jednotlivé metody pracují s různými vahami i dalšími vstupy. Z uvedeného vztahu proto neurčíme směr ani velikost chyby rekonstruované globální teploty. Čtyři období se společnou historií CO₂ nestačí k samostatnému odhadu příčinného účinku.</p><p>Pro přímý test by bylo třeba propojit jednotlivé lokality s místní teplotou, vláhou, živinami a druhovým složením, ověřit jejich odezvu například pomocí experimentů a izotopů a znovu provést výběr i kalibraci bez ověřovacích let. Žádnou hodnotu f jsme do původních řad nezanesli.</p></div>
<details id="co2-zdroje"><summary>Data, zdroje a kontrola výpočtu kapitoly 12a</summary>
<p><strong>CO₂.</strong> Nicholls a Lewis (2021), <a href="https://doi.org/10.5281/zenodo.4589756">RCMIP v5.1.0</a> a <a href="https://doi.org/10.5194/gmd-13-5175-2020">Nicholls a kol. (2020)</a>. Z tabulky <code>rcmip-concentrations-annual-means-v5-1-0.csv</code> používáme řádek <code>historical / World / Atmospheric Concentrations|CO2 / ppm</code>. Historická řada kombinuje informace z různých měření a rekonstrukcí. Vybrali jsme roky 1801–2000 a spočítali čtyři aritmetické průměry po 50 letech. Výřez, jeho agregace a graf CO₂ jsou dostupné pod licencí <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>. <a href="co2_1801_2000.csv">Roční hodnoty CO₂ (CSV)</a>.</p>
<p><strong>Šířky.</strong> Z <a href="../finalni_studie/inputs/phase2_exact_age_period_composite.csv">indexů podle období</a> počítáme pro každou skupinu 100 × (I<sub>p</sub>/I<sub>1801–1850</sub> − 1). Ověřujeme stálost členství, rozdělení 95 lokalit na 18 + 50 + 27 a shodu změn s <a href="../finalni_studie/inputs/stejny_vek_a_lokality_zmena_pct.csv">původním výpočtem fáze 2</a>. Podrobnosti o normalizaci jsou v <a href="#age">kapitole 5</a>. Počítáme z nezaokrouhlených hodnot.</p>
<p><a href="co2_obdobi.csv">Čtyři období, indexy a změny (CSV)</a> · <a href="co2_scenare.csv">Všech 41 scénářů (CSV)</a> · <a href="https://github.com/nabiknab-eng/pages2k-2019-audit/blob/main/publish_editorial.py">Výpočetní skript</a></p></details>
<p class="new-note"><a href="#strucne">Zpět k úvodu</a> · <a href="#verdict">Pokračovat k závěrům</a></p>
</section>"""


def add_carbon(html, site):
    html=replace_once(html,'</head>',CO_STYLE+'</head>')
    html=replace_once(html,'<a href="#verdict">13. Verdikty</a>', '<a href="#co2">12a. CO₂ a letokruhy</a> · <a href="#verdict">13. Verdikty</a>')
    html=replace_once(html,'<section id="verdict">',carbon_section(site)+'\n<section id="verdict">')
    anchor='<p class="new-note"><a href="https://github.com/nabiknab-eng/pages2k-2019-audit/releases/tag/v2.0">'
    html=replace_once(html,anchor,'''<p><strong>Jakou roli mohl hrát CO₂?</strong> Šířky letokruhů se ve dvou skupinách PAGES2k změnily různě. V <a href="#co2">kapitole 12a</a> je porovnáváme s vývojem CO₂. <a href="#co2-test">Vyzkoušejte si, kolik z růstu by zbývalo při různě silném účinku CO₂.</a></p>'''+anchor)
    html=replace_once(html,'Postup doplnění je v <a href="#vr-postup">kapitole 9a</a>.','Nová data a postupy jsou v kapitolách <a href="#vr-postup">9a</a> a <a href="#co2-zdroje">12a</a>.')
    html=replace_once(html,'<h2>13. Hodnocení tvrzení a hranice závěru</h2>','''<h2>13. Hodnocení tvrzení a hranice závěru</h2>
<div class="provenance audit"><p class="source-label">CO DOPLŇUJE WEBOVÁ REVIZE</p><p>U <a href="#overeni">ověření teplotních rekonstrukcí</a> zůstává otevřeno, jak by dopadly při vyloučení ověřovacích let už před výběrem záznamů. U <a href="#co2">šířek letokruhů</a> může přímá odezva na CO₂ měnit odhad zbývajícího růstu. Stejný násobný účinek v obou skupinách PAGES2k však sám nevysvětlí rozdíl mezi jejich růstovými faktory. Příčinu tohoto rozdílu zatím nelze určit.</p></div>''')
    return html


def main(site):
    page = site / PAGE
    html = page.read_bytes().decode("utf-8")
    anchor = '</header>\n<section id="cteni">'
    html = replace_once(html, anchor, '</header>\n' + SUMMARY + '\n<section id="cteni">')
    html = replace_once(
        html,
        'Hlavní experiment používá 257 záznamů vybraných regionálním teplotním screeningem <strong>R-FDR</strong>.',
        SCREENING,
    )
    anchor = '[1, Methods]</a><a class="citation" href="https://doi.org/10.6084/m9.figshare.8137706.v3" title="Neukom et al. Reconstruction ensembles, Figshare 8137706, verze 3; sedm TXT po 1 000 členech.">[4]</a></p>'
    html = replace_once(html, anchor, anchor + CATALOGUE)
    for section_id, detail in APPROVED_DETAILS.items():
        marker = f'<section id="{section_id}">'
        html = replace_once(html, marker, marker + detail)
    html = add_verification(html, site)
    html = add_carbon(html, site)
    page.write_bytes(html.encode("utf-8"))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
