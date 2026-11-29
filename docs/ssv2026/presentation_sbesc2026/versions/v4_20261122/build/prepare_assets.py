"""Extract and crop the logos and title photo from the GCCE template (template file is not modified)."""
import sys, zipfile, io
from pathlib import Path
from PIL import Image, ImageChops

tpl, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
z = zipfile.ZipFile(tpl)
def load(name): return Image.open(io.BytesIO(z.read(f"ppt/media/{name}"))).convert("RGBA")

def trim(im, bg):
    if im.getchannel("A").getextrema()[0] < 255:          # transparent background: trim on alpha
        return im.crop(im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox())
    diff = ImageChops.difference(im.convert("RGB"), Image.new("RGB", im.size, bg))
    return im.crop(diff.getbbox())

# Sidia logo (white background) -> transparent, trimmed
sidia = trim(load("image3.png"), (255, 255, 255))
px = sidia.load()
for y in range(sidia.size[1]):
    for x in range(sidia.size[0]):
        r, g, b, a = px[x, y]
        if r > 245 and g > 245 and b > 245: px[x, y] = (255, 255, 255, 0)
sidia.save(out / "logo_sidia.png")
# Faint "sidia" watermark: word only (top ~68% of the logo), 22% opacity, grey
word = sidia.crop((0, 0, sidia.size[0], int(sidia.size[1] * 0.66)))
word = trim(word, (255, 255, 255))
wm = Image.new("RGBA", word.size)
wp, sp = wm.load(), word.load()
for y in range(word.size[1]):
    for x in range(word.size[0]):
        a = sp[x, y][3]
        wp[x, y] = (150, 155, 170, int(a * 0.28))
wm.save(out / "watermark_sidia.png")
# Samsung logo (light grey background) -> transparent, trimmed
sam = trim(load("image2.png"), (247, 247, 247))
px = sam.load()
for y in range(sam.size[1]):
    for x in range(sam.size[0]):
        r, g, b, a = px[x, y]
        if r > 225 and g > 225 and b > 225: px[x, y] = (255, 255, 255, 0)
sam.save(out / "logo_samsung.png")
# Faded building photo used on the template's title slide
load("image1.png").convert("RGB").save(out / "title_photo.jpg", quality=88)
print("ok", sidia.size, sam.size, wm.size)
