"""Grade 6 pictures that need more than one cut: a sideways map and a two-page map."""
import sys
sys.path.insert(0, "tools")
from PIL import Image
from lessonspec import pic, start
import pictures

start("geo-uz-g6-p1", 7, "x", "grade6/_x.json", first=1)
B, M = "geografiya-6/", pictures.MEDIA / "geografiya-6"


def cut(name, page, region):
    path = M / name
    path.unlink(missing_ok=True)
    pic(B + name, page, region, raw=True)
    image = Image.open(path).convert("RGB")
    image.load()
    path.unlink()
    return image


cut("tmp-a.webp", 137, "52,50,403,563").rotate(-90, expand=True).save(M / "p137-yevrosiyo-olkalari.webp", quality=88)
left, right = cut("tmp-b.webp", 154, "64,48,453,563"), cut("tmp-c.webp", 155, "45,46,450,561")
h = min(left.height, right.height)
both = Image.new("RGB", (left.width + right.width, h), "white")
both.paste(left.crop((0, 0, left.width, h)), (0, 0))
both.paste(right.crop((0, 0, right.width, h)), (left.width, 0))
both.thumbnail((2200, 2200))
both.save(M / "p154-yevrosiyo-tabiiy.webp", quality=88)
pic(B + "p130-osiyo-hayvonlari.webp", 130, "98,48,416,226", raw=True)
