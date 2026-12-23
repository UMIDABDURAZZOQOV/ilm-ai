"""Grade 8 district photos and one-page maps: name -> page, box (print points)."""
PHOTOS = {
 "chorvoq": (110, "84,68,266,180"), "piskom": (110, "183,462,279,606"), "koksuv": (110, "364,352,439,451"),
 "podshoota": (117, "263,69,425,208"), "andijon-ombori": (117, "84,464,227,551"),
 "sangzor": (122, "72,264,224,358"), "turkiston": (122, "321,448,447,541"), "amir-temur-darvozasi": (123, "316,55,425,148"), "aydarkol": (123, "298,478,425,548"),
 "nurota-etagi": (128, "148,54,313,162"), "zarafshon-vodiysi": (129, "256,55,427,203"),
 "zarafshon-tizmasi": (134, "71,56,192,156"), "hisor": (135, "180,67,301,164"), "oqsuv": (135, "317,450,426,550"),
 "uchqizil": (141, "45,218,125,290"), "boysun-darasi": (141, "337,468,427,605"), "hisor-etagi": (141, "45,534,160,601"),
 "qum-osimliklari": (154, "114,65,240,176"), "tomditov": (154, "69,441,306,543"), "chayon": (155, "261,166,421,252"),
 "mustahkam-qum": (158, "275,56,442,143"), "qarqara": (158, "387,491,442,576"), "yumron": (163, "360,199,404,286"), "shorxok": (163, "47,95,114,184"), "qandim": (163, "219,515,295,565"),
 "chirchiq-xaritasi": (110, "69,52,453,610"), "surxondaryo-xaritasi": (141, "45,52,428,614"), "amudaryo-xaritasi": (158, "68,44,453,597"), "ustyurt-xaritasi": (163, "46,45,428,595"),
}
def cut(pic):
    return {n: pic(f"geografiya-8/p{p:03d}-{n}.webp", p, b, raw=True) for n, (p, b) in PHOTOS.items()}
