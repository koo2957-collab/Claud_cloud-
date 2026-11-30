# 전·후 사진을 나란히 보여 주는 보고 파일 만들기 → 저장소 맨 위 「바뀐_화면_보고.html」
#   python tools/_tour/report.py   (before/ · after/ 에 같은 이름의 tour_NN_이름.png가 있어야 함 — mk_tour.py 참고)
#   사진은 가로 1200으로 줄인 JPG로 tools/_tour/rep/ 에 두고, 보고 파일은 그 사진을 가리킴(저장소에는 올리지 않음)
import os, glob, html, json, sys
from PIL import Image, ImageChops
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(os.path.dirname(here))
rep = os.path.join(here, 'rep')
os.makedirs(rep, exist_ok=True)
NOTES = {}   # 장면 이름 → 바뀐 점 한 줄 (notes.json)
try: NOTES = json.load(open(os.path.join(here, 'notes.json'), encoding='utf-8'))
except Exception: pass
SUMMARY = ''
try: SUMMARY = open(os.path.join(here, 'summary.html'), encoding='utf-8').read()
except Exception: pass
rows = []
for b in sorted(glob.glob(os.path.join(here, 'before', 'tour_*.png'))):
    name = os.path.basename(b)
    a = os.path.join(here, 'after', name)
    if not os.path.exists(a): continue
    ib, ia = Image.open(b).convert('RGB'), Image.open(a).convert('RGB')
    pct = 100.0
    if ib.size == ia.size:
        d = ImageChops.difference(ib, ia).convert('L').point(lambda v: 255 if v > 24 else 0)
        pct = 100.0 * sum(d.histogram()[255:]) / (ib.size[0] * ib.size[1])
    key = name[:-4]
    for im, tag in ((ib, 'b'), (ia, 'a')):
        w = 1200; im2 = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
        im2.save(os.path.join(rep, f'{key}_{tag}.jpg'), quality=86)
    rows.append((key, pct))
def label(key): return key.split('_', 2)[2].replace('_', ' · ')
cards = []
for key, pct in rows:
    note = NOTES.get(key.split('_', 2)[2], '')
    big = ' big' if pct >= 3 or note else ''
    cards.append(f'''<section class="s{big}" id="{html.escape(key)}">
  <h3><span class="no">{key.split('_')[1]}</span>{html.escape(label(key))}<span class="pct">달라진 정도 {pct:.1f}%</span></h3>
  {f'<p class="note">{note}</p>' if note else ''}
  <div class="pair"><figure><figcaption>고치기 전</figcaption><a href="tools/_tour/rep/{key}_b.jpg" target="_blank"><img loading="lazy" src="tools/_tour/rep/{key}_b.jpg" alt="고치기 전"></a></figure>
  <figure><figcaption class="after">고친 뒤</figcaption><a href="tools/_tour/rep/{key}_a.jpg" target="_blank"><img loading="lazy" src="tools/_tour/rep/{key}_a.jpg" alt="고친 뒤"></a></figure></div>
</section>''')
toc = ''.join(f'<a href="#{html.escape(k)}"{" class=big" if (p >= 3 or NOTES.get(k.split("_", 2)[2])) else ""}>{k.split("_")[1]} {html.escape(label(k))}</a>' for k, p in rows)
doc = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>바뀐 화면 보고</title>
<style>
body{{font-family:'Pretendard','Malgun Gothic',sans-serif;margin:0;background:#f1f4f8;color:#1e293b;line-height:1.6}}
header{{background:#0d1b2e;color:#fff;padding:22px 32px}} header h1{{margin:0 0 4px;font-size:1.3rem}} header p{{margin:0;opacity:.8;font-size:.9rem}}
main{{max-width:1500px;margin:0 auto;padding:20px 24px 60px}}
.sum{{background:#fff;border:1px solid #dfe5ee;border-radius:12px;padding:18px 24px;margin-bottom:18px}} .sum h2{{font-size:1.05rem;margin:14px 0 6px}} .sum h2:first-child{{margin-top:0}}
.sum table{{border-collapse:collapse;width:100%;font-size:.9rem}} .sum td,.sum th{{border-bottom:1px solid #e8edf5;padding:7px 10px;text-align:left;vertical-align:top}} .sum th{{color:#64748b;font-weight:600;white-space:nowrap;width:150px}}
nav{{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:18px}} nav a{{font-size:.78rem;padding:3px 9px;border-radius:999px;background:#fff;border:1px solid #dfe5ee;color:#475569;text-decoration:none}} nav a.big{{border-color:#2563eb;color:#2563eb;font-weight:600}}
.s{{background:#fff;border:1px solid #dfe5ee;border-radius:12px;padding:14px 18px 18px;margin-bottom:16px}} .s.big{{border-color:#93b4f5}}
.s h3{{margin:0 0 8px;font-size:1rem;display:flex;align-items:center;gap:10px}} .no{{background:#0d1b2e;color:#fff;border-radius:6px;padding:1px 8px;font-size:.8rem}} .pct{{margin-left:auto;font-size:.78rem;font-weight:500;color:#94a3b8}}
.note{{margin:0 0 10px;padding:8px 12px;background:#eff6ff;border-radius:8px;font-size:.9rem}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:12px}} figure{{margin:0}} figcaption{{font-size:.78rem;font-weight:700;color:#64748b;margin-bottom:4px}} figcaption.after{{color:#2563eb}}
img{{width:100%;border:1px solid #dfe5ee;border-radius:8px;display:block}}
@media(max-width:1100px){{.pair{{grid-template-columns:1fr}}}}
</style></head><body>
<header><h1>바뀐 화면 보고</h1><p>화면 {len(rows)}곳을 같은 순서로 찍어 고치기 전·고친 뒤를 나란히 놓았습니다. 사진을 누르면 크게 보입니다. 파란 테두리는 눈에 띄게 달라진 화면입니다.</p></header>
<main>{SUMMARY}<nav>{toc}</nav>{''.join(cards)}</main></body></html>'''
out = os.path.join(root, '바뀐_화면_보고.html')
open(out, 'w', encoding='utf-8').write(doc)
print(out, len(rows), '장면')
