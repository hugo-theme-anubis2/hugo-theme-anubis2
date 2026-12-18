import json, re, sys
d = json.load(open(sys.argv[1])); K = d['K']; outdir = sys.argv[2]
split = 136*K
def bbox(ps):
    xs=[];ys=[]
    for _,_,p in ps:
        nums=list(map(float,re.findall(r'-?\d+\.?\d*',p)))
        xs+=nums[0::2]; ys+=nums[1::2]
    return min(xs),min(ys),max(xs),max(ys)
mark=[p for p in d['paths'] if p[1]<split]; word=[p for p in d['paths'] if p[0]>split]
def g(ps, dx, dy, s=1.0):
    return f'<g transform="translate({dx:.1f},{dy:.1f}) scale({s})">' + '<path d="' + ''.join(p for _,_,p in ps) + '"/>' + '</g>'
mb=bbox(mark); wb=bbox(word)
pad=8
def svg(w,h,body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" fill="currentColor" fill-rule="evenodd">{body}</svg>'
# mark alone
open(f'{outdir}/logo-mark.svg','w').write(svg(mb[2]-mb[0]+2*pad, mb[3]-mb[1]+2*pad, g(mark,-mb[0]+pad,-mb[1]+pad)))
# horizontal lockup: mark, gap, wordmark scaled so its cap height is ~55% of mark height, baseline-aligned to the mark bottom
mh=mb[3]-mb[1]; ww=wb[2]-wb[0]; wh=wb[3]-wb[1]
s=(mh*0.42)/wh
gap=mh*0.22
W=(mb[2]-mb[0])+gap+ww*s+2*pad; H=mh+2*pad
body=g(mark,-mb[0]+pad,-mb[1]+pad)+g(word,(mb[2]-mb[0])+gap+pad-wb[0]*s, pad+mh*0.53-wb[1]*s, s)
open(f'{outdir}/logo-lockup.svg','w').write(svg(W,H,body))
# stacked (original arrangement)
W2=max(mb[2]-mb[0],ww)+2*pad; H2=wb[3]-mb[1]+2*pad
open(f'{outdir}/logo-stacked.svg','w').write(svg(W2,H2,g(mark,(W2-(mb[2]-mb[0]))/2-mb[0],-mb[1]+pad)+g(word,(W2-ww)/2-wb[0],-mb[1]+pad)))
print(mb,wb)
