"""Our maps for grade 8 (Central Asia and Uzbekistan): python tools/ourmaps8.py [name]"""
import sys
from worldmap import draw
B = "geografiya-8/"
ALL = {}
def add(name, **k): ALL[name] = k
C8 = ["#f6c6b0", "#f5e0a0", "#c9e2a8", "#a9d8c8", "#b6cdee", "#d8bfe6", "#f2b8cc", "#d9cfae"]
M, L = (200, 150, 95, 150), (225, 195, 130, 150)  # mountains, low mountains: rough outlines
TY = [(69.2, 41.2), (71, 42.9), (75, 43.3), (78, 45.3), (82, 45.6), (81, 43), (80, 41.6), (76, 40.2), (73.8, 40.4), (72.8, 41.3), (71, 41.2)]
PO = [(66, 39.9), (70, 40), (73.5, 40), (75.5, 38.6), (74.5, 36.5), (71, 36.2), (68, 34.8), (64, 34.7), (64, 35.2), (68, 35.9), (70, 37.6), (67.6, 38.4), (66.6, 38.6)]
KO = [(54.8, 39.2), (56.5, 38.6), (59.5, 37.3), (60, 36.4), (57, 37.2), (55, 38)]
QP = [(67, 50.6), (72, 51), (77, 50.6), (80, 49.4), (77, 48), (70, 47.8), (67, 48.6)]
add("m-orta-osiyo", areas=[(TY, M), (PO, M), (KO, M), (QP, L)], center=(67, 43.5), span=(38, 22), borders=False, river_rank=6, fine=True, marks=[
    ("big", 66.6, 43.3, "TURON TEKISLIGI"), ("land", 72, 49.3, "Qozog‘iston past tog‘lari"), ("land", 55.5, 43.6, "Ustyurt"), ("land", 64, 41.9, "Qizilqum"), ("land", 59.5, 39.4, "Qoraqum"),
    ("land", 77.5, 41.6, "TYANSHAN"), ("land", 73.3, 38.4, "POMIR"), ("land", 57, 37.9, "Kopetdog‘"), ("land", 69.5, 35.6, "Hindukush"), ("land", 64.5, 50.6, "To‘rg‘ay"), ("land", 71, 46.2, "Betpaqdala"),
    ("river", 62, 41.0, "Amudaryo", -10, 14), ("river", 65.5, 44.9, "Sirdaryo"), ("river", 77.6, 43.9, "Ili"), ("sea", 59.6, 45.2, "Orol"), ("sea", 74.5, 46.7, "Balxash"), ("river", 77.3, 42.75, "Issiqko‘l"), ("sea", 51, 41.5, "Kaspiy\ndengizi")])
add("m-orta-osiyo-siyosiy", center=(67, 43.5), span=(40, 24), rivers=False, fills={"KAZ": C8[1], "UZB": C8[2], "TKM": C8[0], "KGZ": C8[4], "TJK": C8[5]}, marks=[
    ("big", 67, 48.5, "QOZOG‘ISTON"), ("big", 62.7, 42.6, "O‘ZBEKISTON"), ("big", 58.6, 39.3, "TURKMANISTON"), ("land", 75.2, 41.6, "QIRG‘IZISTON"), ("land", 72, 38.0, "TOJIKISTON"),
    ("city", 69.25, 41.3, "Toshkent", -10, -4), ("city", 71.43, 51.13, "Ostona"), ("city", 74.6, 42.87, "Bishkek"), ("city", 68.78, 38.55, "Dushanbe", -10, 0), ("city", 58.38, 37.95, "Ashxobod", 0, 10),
    ("land", 66, 34.7, "Afg‘oniston"), ("land", 56, 35, "Eron"), ("land", 82, 41.5, "Xitoy"), ("land", 60, 53.7, "Rossiya"), ("sea", 51, 41.8, "Kaspiy\ndengizi"), ("sea", 59.6, 45.2, "Orol"), ("sea", 75, 46.6, "Balxash")])
add("m-uzb", center=(64.7, 41.3), span=(18.6, 9.6), river_rank=8, fine=True, fills={"UZB": "#e6efc6"}, marks=[
    ("land", 57.6, 43.6, "Ustyurt"), ("big", 63.6, 42.3, "QIZILQUM"), ("land", 65.9, 40.55, "Nurota tog‘lari"), ("land", 68.3, 40.4, "Mirzacho‘l"), ("land", 71.2, 40.5, "Farg‘ona\nvodiysi"), ("land", 70.4, 41.75, "Chatqol"),
    ("land", 65.4, 38.75, "Qarshi cho‘li"), ("land", 67.7, 38.9, "Hisor"), ("river", 61.5, 41.05, "Amudaryo", -20, 10), ("river", 67, 42.6, "Sirdaryo"), ("river", 65.4, 40.05, "Zarafshon"), ("river", 66.8, 40.95, "Aydarko‘l"), ("sea", 59.5, 44.8, "Orol"),
    ("city", 69.25, 41.3, "Toshkent"), ("city", 59.6, 42.46, "Nukus"), ("city", 64.42, 39.77, "Buxoro"), ("city", 66.96, 39.65, "Samarqand"), ("city", 67.28, 37.23, "Termiz"), ("city", 72.35, 40.78, "Andijon", 0, -8), ("city", 60.36, 41.38, "Xiva", -10, 0)])
UZ = dict(center=(64.7, 41.3), span=(18.6, 9.6), river_rank=8, fine=True, fills={"UZB": "#e6efc6"})
add("m-uzb-qoshnilar", center=(65, 41), span=(24, 15), rivers=False, fine=True, fills={"KAZ": C8[1], "UZB": C8[2], "TKM": C8[0], "KGZ": C8[4], "TJK": C8[5], "AFG": C8[7]}, marks=[
    ("big", 63.4, 42.2, "O‘ZBEKISTON"), ("land", 65.5, 46, "QOZOG‘ISTON"), ("land", 59.5, 39.3, "TURKMANISTON"), ("land", 74.3, 41.7, "QIRG‘IZISTON"), ("land", 71.6, 38.2, "TOJIKISTON"), ("land", 66, 35, "AFG‘ONISTON"),
    ("sea", 59.4, 45.3, "Orol"), ("city", 69.25, 41.3, "Toshkent", -10, -6)])
add("m-uzb-qazilma", **{**UZ, "rivers": False}, marks=[
    ("peak", 64.57, 41.5, "Muruntov: oltin"), ("peak", 63.8, 42.3, "Ko‘kpatas: oltin", -10, 0), ("peak", 64.5, 38.75, "Ko‘kdumaloq: neft", -10, 8), ("peak", 65.15, 39.3, "Muborak: gaz", -10, -8), ("peak", 65.95, 38.5, "Sho‘rtan: gaz", 0, 10),
    ("peak", 71.4, 40.85, "Mingbuloq: neft", 0, 10), ("peak", 69.65, 40.82, "Qalmoqqir: mis", -10, 6), ("peak", 70.15, 41.02, "Angren: ko‘mir", 0, -16), ("peak", 68.0, 38.6, "Sharg‘un: ko‘mir"), ("peak", 57.6, 44.0, "Kuanish: gaz"),
    ("city", 69.25, 41.3, "Toshkent", -10, -10)])
UT = (214, 170, 110, 170)
add("m-uzb-tog", **UZ, areas=[([(69.4, 41.35), (70.3, 42.3), (71.3, 42.5), (71.6, 42), (71.0, 41.4), (70.7, 40.95), (69.8, 40.7), (69.5, 40.9), (70.2, 41.2)], UT), ([(66.7, 38.2), (66.5, 39.15), (67.4, 39.35), (69.5, 39.3), (69.5, 38.75), (68.2, 38.65), (67.5, 37.9), (66.9, 37.6)], UT), ([(65.0, 40.5), (65.3, 40.75), (67.2, 40.6), (68.2, 40.1), (69.8, 39.95), (71.5, 40.0), (73, 40.0), (73, 39.5), (68, 39.4), (66.8, 39.3), (67.5, 39.7), (67.2, 40.1)], UT)], marks=[
    ("peak", 68.17, 38.97, "Hazrat Sulton\n4643 m"), ("peak", 70.05, 41.5, "Katta Chimyon 3309 m", 0, 6), ("peak", 66.75, 40.5, "Hayotboshi 2169 m", -10, -10), ("dot", 63.2, 42.1, "Mingbuloq botig‘i\n−12 m"), ("land", 57.6, 43.6, "Ustyurt"), ("land", 63.8, 41.4, "Qizilqum"),
    ("land", 71.6, 40.62, "Farg‘ona vodiysi"), ("land", 67.0, 38.55, "Hisor"), ("land", 70.4, 39.7, "Turkiston tog‘lari"), ("land", 71.2, 42.7, "G‘arbiy Tyanshan"), ("river", 67.9, 41.6, "Sirdaryo", -30), ("river", 61.5, 41.05, "Amudaryo", -20, 10)])
RV = "#4a90c8"
add("m-uzb-suv", **UZ, lines=[([(67.3, 39.05), (66.9, 39.0), (66.4, 38.9), (65.8, 38.85), (65.3, 38.95), (65, 39.2)], RV, 2), ([(67.95, 38.4), (67.8, 38.0), (67.5, 37.65), (67.3, 37.25)], RV, 2), ([(70.05, 41.63), (69.6, 41.45), (69.2, 41.2), (68.8, 40.95)], RV, 2), ([(70.4, 41.3), (70.1, 41.0), (69.6, 40.85), (69.0, 40.7)], RV, 2)], marks=[
    ("river", 61.3, 40.9, "AMUDARYO", -30, 0), ("river", 66.6, 42.8, "SIRDARYO", -30), ("river", 65.4, 40.2, "Zarafshon"), ("river", 65.6, 38.95, "Qashqadaryo", 0, 28), ("river", 67.9, 37.85, "Surxondaryo", 45), ("river", 69.3, 41.7, "Chirchiq"), ("river", 71, 40.55, "Farg‘ona vodiysi"),
    ("sea", 59.5, 44.8, "Orol"), ("river", 66.5, 40.9, "Aydarko‘l"), ("river", 57.5, 42.35, "Sariqamish"), ("dot", 70.05, 41.63, "Chorvoq", 0, 8), ("dot", 61.4, 41.2, "Tuyamo‘yin"), ("dot", 66.25, 39.85, "Kattaqo‘rg‘on", -10, 8), ("dot", 73.05, 40.77, "Andijon", 0, 12)])
S = sys.argv[1:]
if __name__ == "__main__":
    for n, k in ALL.items():
        if not S or n in S: print(draw(B + n + ".webp", **k))
