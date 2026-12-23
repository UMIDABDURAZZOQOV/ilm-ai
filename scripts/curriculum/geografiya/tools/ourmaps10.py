"""Our maps for grade 10: python tools/ourmaps10.py [name]"""
import sys
from worldmap import draw
B = "geografiya-10/"
ALL = {}
def add(name, **k): ALL[name] = k
O = [("ocean", -140, 5, "TINCH OKEAN"), ("ocean", -32, 25, "ATLANTIKA\nOKEANI"), ("ocean", 80, -30, "HIND OKEANI")]
BL, OR, GR, YE = "#5b9fe8", "#f19a5b", "#79c48a", "#f2cf5b"
def paint(**groups): return {c: col for col, codes in groups.values() for c in codes.split()}
W = dict(world=True, detail="110m", width=1300)
add("m-ichki", **W, fills=paint(a=(OR, "AUT BLR CHE CZE HUN SVK SRB MKD MDA KOS KAZ KGZ TJK TKM UZB AFG MNG NPL BTN LAO ARM AZE TCD NER MLI BFA CAF SDS ETH UGA RWA BDI ZMB ZWE MWI BWA LSO SWZ BOL PRY"))
    , marks=O, legend=[(OR, "Dengizga chiqa olmaydigan davlatlar")])
add("m-guruhlar", **W, fills=paint(a=(BL, "USA CAN JPN DEU FRA GBR ITA"), b=(OR, "CHN IND BRA MEX"), c=(GR, "SAU ARE QAT KWT OMN BRN BHR"), d=(YE, "TUR IRN PAK IDN ARG")),
    marks=O, legend=[(BL, "Katta yettilik"), (OR, "Tayanch rivojlanayotgan"), (GR, "Neft eksport qiluvchi"), (YE, "Yirik industrial-agrar")])
add("m-federativ", **W, fills=paint(a=(BL, "AUT BEL BIH DEU RUS CHE IND PAK IRQ MYS NPL ARE NGA ETH SDN SDS COM SOM USA ARG BRA CAN MEX VEN AUS FSM")), marks=O, legend=[(BL, "Federativ davlatlar"), ("#f3ecd6", "Unitar davlatlar")])
add("m-opek", **W, fills=paint(a=(OR, "AGO ARE GNQ IRN GAB DZA IRQ COG KWT LBY NGA SAU VEN")), marks=O, legend=[(OR, "OPEK a‘zolari, 2022-yil")])
add("m-markazlar", **W, fills=paint(a=(BL, "USA CAN"), b=(GR, "AUT BEL BGR HRV CYP CZE DNK EST FIN FRA DEU GRC HUN IRL ITA LVA LTU LUX MLT NLD POL PRT ROU SVK SVN ESP SWE"), c=(OR, "CHN"), d=(YE, "JPN IND BRA MEX RUS KAZ BLR UZB ARE SAU QAT KWT")),
    marks=O, legend=[(BL, "Shimoliy Amerika"), (GR, "Yevropa Ittifoqi"), (OR, "Xitoy"), (YE, "Boshqa markazlar")])
add("m-dengiz-yollari", **{**W, "borders": False}, marks=O[:1] + [("num", 32.5, 30, "1"), ("num", -80, 9, "2"), ("num", 101, 2.5, "3"), ("num", 43.4, 12.6, "4"), ("num", 56.5, 26.5, "5"), ("num", -5.6, 36, "6"), ("num", 29, 41.5, "7"), ("num", 1, 50.5, "8")],
    legend=[(None, "Kanallar: 1 — Suvaysh, 2 — Panama"), (None, "Bo‘g‘izlar: 3 — Malakka, 4 — Bob-al-Mandeb"), (None, "5 — Xormuz, 6 — Gibraltar"), (None, "7 — Bosfor, 8 — La Mansh")])
PU = "#b79be0"
SW = "AFG ARM BHR ARE GEO IRN JOR IRQ ISR PSX CYP CYN LBN AZE QAT KWT SAU SYR TUR OMN YEM"
OS = dict(center=(92, 26), span=(120, 78), rivers=False, detail="110m", width=1200, borders=True)
add("m-osiyo", **OS, fills=paint(a=(OR, SW), b=(YE, "KGZ KAZ UZB TJK TKM"), c=(GR, "BGD BTN IND MDV NPL PAK LKA"), d=(BL, "PRK KOR MNG CHN JPN TWN"), e=(PU, "BRN PHL IDN KHM LAO MYS MMR TLS SGP THA VNM")),
    marks=[("ocean", 72, -4, "HIND OKEANI")], legend=[(YE, "Markaziy Osiyo"), (OR, "Janubi-g‘arbiy Osiyo"), (GR, "Janubiy Osiyo"), (BL, "Sharqiy Osiyo"), (PU, "Janubi-sharqiy Osiyo")])
add("m-osiyo-iqtisod", **OS, fills=paint(a=(BL, "JPN ISR"), b=(OR, "CHN IND"), c=(GR, "KOR SGP MYS THA"), d=(YE, "IDN PAK PHL VNM TUR IRN"), e=(PU, "SAU ARE QAT KWT OMN BHR BRN")),
    marks=[("ocean", 72, -4, "HIND OKEANI")], legend=[(BL, "Rivojlangan"), (OR, "Tayanch rivojlanayotgan"), (GR, "Yangi industrial"), (YE, "Industrial-agrar"), (PU, "Neft eksport qiluvchi")])
add("m-fors", center=(48, 24.5), span=(32, 23), rivers=False, detail="50m", width=1100, fills=paint(a=(OR, "SAU"), b=(GR, "OMN"), c=(BL, "ARE"), d=(PU, "QAT"), e=(YE, "KWT"), f=("#e86a6a", "BHR")),
    marks=[("num", 50.5, 26.1, "1"), ("num", 51.2, 25.2, "2"), ("num", 47.6, 29.4, "3"), ("num", 54, 23.5, "4"), ("num", 56.5, 21, "5"), ("num", 45, 24, "6")],
    legend=[(None, "1 — Bahrayn, 2 — Qatar, 3 — Kuvayt"), (None, "4 — BAA, 5 — Ummon"), (None, "6 — Saudiya Arabistoni")])
add("m-afrika", center=(18, 2), span=(78, 78), rivers=False, detail="110m", width=1000, fills=paint(a=(OR, "MAR ESH SAH DZA TUN LBY EGY"), b=(GR, "MRT MLI NER TCD SDN SEN GMB GNB GIN SLE LBR CIV BFA GHA TGO BEN NGA CMR CAF SDS ETH ERI DJI SOM SOL KEN UGA RWA BDI TZA COD COG GAB GNQ AGO ZMB MWI MOZ ZWE BWA NAM SWZ LSO MDG"), c=(BL, "ZAF")),
    marks=[("ocean", -14, -14, "ATLANTIKA\nOKEANI"), ("ocean", 50, -32, "HIND\nOKEANI")], legend=[(OR, "Shimoliy Afrika"), (GR, "Tropik Afrika"), (BL, "JAR")])
add("m-amerika", center=(-85, 10), span=(130, 150), rivers=False, detail="110m", width=1000, fills=paint(a=(BL, "USA CAN"), b=(OR, "MEX GTM BLZ SLV HND NIC CRI PAN CUB JAM HTI DOM BHS PRI TTO COL VEN GUY SUR GUF ECU PER BOL BRA PRY CHL ARG URY FLK"), c=(GR, "GRL")),
    marks=[("ocean", -122, -8, "TINCH\nOKEAN"), ("ocean", -42, 26, "ATLANTIKA\nOKEANI")], legend=[(BL, "Shimoliy Amerika"), (OR, "Lotin Amerikasi"), (GR, "Grenlandiya (Daniya)")])
if __name__ == "__main__":
    for n in sys.argv[1:] or ALL: draw(B + n + ".webp", **ALL[n]); print(n)
