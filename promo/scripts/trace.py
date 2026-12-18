import sys, numpy as np, potrace
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
K = 8
im = Image.open(src).convert('L')
big = im.resize((im.width*K, im.height*K), Image.BICUBIC).filter(ImageFilter.GaussianBlur(K*0.6))
a = np.array(big) < 140
# rows that contain ink, to split the mark from the wordmark
rows = np.where(a.any(axis=1))[0]
gaps = np.where(np.diff(rows) > K*2)[0]
print('ink rows', rows[0]//K, rows[-1]//K, 'gaps at', [(rows[g]//K, rows[g+1]//K) for g in gaps])
bm = potrace.Bitmap(a)
plist = bm.trace(turdsize=K*K*2, alphamax=1.0, opticurve=True, opttolerance=0.2)
def path_d(curve):
    s = curve.start_point
    d = [f'M{s.x:.1f},{s.y:.1f}']
    for seg in curve.segments:
        if seg.is_corner:
            d.append(f'L{seg.c.x:.1f},{seg.c.y:.1f}L{seg.end_point.x:.1f},{seg.end_point.y:.1f}')
        else:
            d.append(f'C{seg.c1.x:.1f},{seg.c1.y:.1f} {seg.c2.x:.1f},{seg.c2.y:.1f} {seg.end_point.x:.1f},{seg.end_point.y:.1f}')
    return ''.join(d)+'Z'
paths=[]
for c in plist:
    ys=[c.start_point.y]+[s.end_point.y for s in c.segments]
    paths.append((min(ys), max(ys), path_d(c)))
import json; json.dump({'w':big.width,'h':big.height,'paths':paths,'K':K}, open(out,'w'))
print(len(paths),'paths')
