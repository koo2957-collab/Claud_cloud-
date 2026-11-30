# 사진 여러 장을 한 장으로(확인용): python sheet.py <폴더> <결과.png> [열 수] [시작] [개수]
import sys, os, glob
from PIL import Image, ImageDraw
d, out = sys.argv[1], sys.argv[2]
cols = int(sys.argv[3]) if len(sys.argv) > 3 else 4
fs = sorted(glob.glob(os.path.join(d, 'tour_*.png')))
a = int(sys.argv[4]) if len(sys.argv) > 4 else 0
k = int(sys.argv[5]) if len(sys.argv) > 5 else len(fs)
fs = fs[a:a + k]
W = 620
ims = []
for f in fs:
    im = Image.open(f).convert('RGB')
    h = int(im.height * W / im.width)
    im = im.resize((W, h))
    ImageDraw.Draw(im).rectangle([0, 0, 60, 26], fill=(220, 38, 38))
    ImageDraw.Draw(im).text((6, 6), os.path.basename(f)[5:7], fill=(255, 255, 255))
    ims.append(im)
rows = (len(ims) + cols - 1) // cols
H = max(i.height for i in ims)
sheet = Image.new('RGB', (cols * W + (cols + 1) * 8, rows * H + (rows + 1) * 8), (40, 40, 40))
for n, im in enumerate(ims):
    sheet.paste(im, (8 + (n % cols) * (W + 8), 8 + (n // cols) * (H + 8)))
sheet.save(out)
print(out, len(ims))
