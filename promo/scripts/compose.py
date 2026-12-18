import sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
R, O = sys.argv[1], sys.argv[2]
S = 2  # supersample

def rounded(im, r):
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.size[0]-1, im.size[1]-1), r, fill=255)
    out = im.convert('RGBA'); out.putalpha(m); return out

def shadow(canvas, box, r, blur, dy, alpha):
    x0, y0, x1, y1 = box
    sh = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0+dy, x1, y1+dy), r, fill=(15, 23, 42, alpha))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))

def load_css(src, css_w):
    """open a capture and return (image, px-per-css-px)"""
    im = Image.open(src).convert('RGB'); return im, im.size[0] / css_w

def window(canvas, src, css_w, css_h, x, y, w, r, border):
    im, k = load_css(src, css_w)
    im = im.crop((0, 0, im.size[0], round(css_h * k)))
    h = round(im.size[1] * w / im.size[0])
    im = im.resize((w, h), Image.LANCZOS)
    shadow(canvas, (x, y, x+w, y+h), r, 18*S, 4*S, 40)
    shadow(canvas, (x, y, x+w, y+h), r, 40*S, 22*S, 46)
    canvas.alpha_composite(rounded(im, r), (x, y))
    ImageDraw.Draw(canvas).rounded_rectangle((x, y, x+w-1, y+h-1), r, outline=border, width=S)
    return h

def logo(name, width, rgb):
    m = Image.open(f'{R}/logo-{name}-k.png').convert('RGBA').getchannel('A')
    h = round(m.size[1] * width / m.size[0])
    m = m.resize((width, h), Image.LANCZOS)
    im = Image.new('RGBA', m.size, rgb + (255,)); im.putalpha(m); return im

def hgrad(w, h, stops):
    """horizontal gradient from [(pos, rgb), ...]"""
    row = Image.new('RGB', (w, 1))
    px = row.load()
    for x in range(w):
        t = x / (w - 1)
        for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
            if p0 <= t <= p1:
                f = (t - p0) / (p1 - p0 or 1)
                px[x, 0] = tuple(round(a + (b - a) * f) for a, b in zip(c0, c1)); break
    return row.resize((w, h))

def iphone(screen, sw):
    """iPhone 18 Pro Max-style device around a 440x956pt screen, drawn at sw px screen width.
    Our own drawing: thin black border, titanium band, Dynamic Island, side buttons."""
    k = sw / 440
    sh_ = round(956 * k)
    screen = screen.resize((sw, sh_), Image.LANCZOS)
    bez, band, btn = round(7*k), round(4*k), round(3*k)
    rs = round(55*k); rb = rs + bez; ro = rb + band
    fw, fh = sw + 2*(bez+band), sh_ + 2*(bez+band)
    W, H = fw + 2*btn, fh
    dev = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    metal = [(0, (110, 113, 119)), (0.04, (196, 199, 204)), (0.12, (150, 153, 159)),
             (0.88, (150, 153, 159)), (0.96, (196, 199, 204)), (1, (110, 113, 119))]
    # side buttons (behind the band); y in pt from top of screen
    bd = ImageDraw.Draw(dev)
    def button(side, y0, y1):
        x0 = 0 if side == 'L' else W - btn - round(4*k)
        x1 = btn + round(4*k) if side == 'L' else W - 1
        bd.rounded_rectangle((x0, round((y0)*k)+bez+band, x1, round(y1*k)+bez+band), round(2*k), fill=(132, 135, 141))
    button('L', 185, 218)   # action button
    button('L', 262, 322)   # volume up
    button('L', 338, 398)   # volume down
    button('R', 290, 390)   # side button
    # camera control: flush sapphire, drawn later on the band
    # titanium band
    m = Image.new('L', (fw, fh), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, fw-1, fh-1), ro, fill=255)
    bandim = hgrad(fw, fh, metal).convert('RGBA'); bandim.putalpha(m)
    dev.alpha_composite(bandim, (btn, 0))
    d = ImageDraw.Draw(dev)
    d.rounded_rectangle((btn, 0, btn+fw-1, fh-1), ro, outline=(92, 95, 101), width=max(1, round(.8*k)))
    d.rounded_rectangle((btn+round(1.6*k), round(1.6*k), btn+fw-1-round(1.6*k), fh-1-round(1.6*k)),
                        ro-round(1.6*k), outline=(214, 217, 221), width=max(1, round(.6*k)))
    # camera control on right band
    cy0, cy1 = round(560*k)+bez+band, round(640*k)+bez+band
    d.rounded_rectangle((W-btn-round(2.2*k), cy0, W-btn+round(.6*k), cy1), round(1.5*k), fill=(70, 72, 77))
    # black glass border
    d.rounded_rectangle((btn+band, band, btn+fw-1-band, fh-1-band), rb, fill=(8, 8, 10))
    # screen
    dev.alpha_composite(rounded(screen, rs), (btn+band+bez, band+bez))
    # Dynamic Island + home indicator
    ix, iy = btn+band+bez, band+bez
    iw, ih = round(125*k), round(37*k)
    d.rounded_rectangle((ix+(sw-iw)//2, iy+round(11*k), ix+(sw+iw)//2, iy+round(11*k)+ih), ih//2, fill=(0, 0, 0))
    hw, hh = round(140*k), max(2, round(5*k))
    d.rounded_rectangle((ix+(sw-hw)//2, iy+sh_-round(13*k)-hh, ix+(sw+hw)//2, iy+sh_-round(13*k)), hh//2, fill=(235, 236, 238))
    return dev, (btn, 0, btn+fw, fh), ro


def macbook(screen, sw):
    """MacBook Pro 14-inch-style laptop, front view, around a 1512x982pt screen at sw px wide.
    Our own drawing: black bezel with notch, aluminium lid edge, base with front finger notch."""
    k = sw / 1512
    sh_ = round(982 * k)
    screen = screen.resize((sw, sh_), Image.LANCZOS)
    side, top, bot, edge = round(20*k), round(20*k), round(40*k), max(2, round(4*k))
    lw, lh = sw + 2*(side+edge), sh_ + top + bot + 2*edge
    bw, bh = round(lw * 1.035), max(6, round(34*k))
    W, H = bw, lh + bh
    dev = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(dev)
    lx = (bw - lw)//2
    ro = round(34*k)
    # lid: aluminium edge, then black glass
    d.rounded_rectangle((lx, 0, lx+lw-1, lh+ro), ro, fill=(168, 171, 176), outline=(120, 123, 129), width=max(1, round(k)))
    d.rounded_rectangle((lx+edge, edge, lx+lw-1-edge, lh+ro), ro-edge, fill=(8, 8, 10))
    # screen: rounded top corners, square bottom
    m = Image.new('L', screen.size, 0)
    md = ImageDraw.Draw(m); rs = round(18*k)
    md.rounded_rectangle((0, 0, sw-1, sh_+rs), rs, fill=255)
    sc = screen.convert('RGBA'); sc.putalpha(m)
    sx, sy = lx+edge+side, edge+top
    dev.alpha_composite(sc, (sx, sy))
    # notch with camera
    nw, nh, nr = round(200*k), round(32*k), round(10*k)
    d.rounded_rectangle((sx+(sw-nw)//2, sy-nr, sx+(sw+nw)//2, sy+nh), nr, fill=(8, 8, 10))
    cr = max(1, round(4*k)); cx, cy = sx+sw//2, sy+nh//2 - round(2*k)
    d.ellipse((cx-cr, cy-cr, cx+cr, cy+cr), fill=(30, 33, 42))
    # hinge shadow + base
    by = lh
    base = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
    g = hgrad(bh, 1, [(0, (214, 216, 220)), (0.35, (186, 189, 194)), (1, (132, 135, 141))]).rotate(-90, expand=True).resize((bw, bh))
    bm = Image.new('L', (bw, bh), 0)
    ImageDraw.Draw(bm).rounded_rectangle((0, -bh, bw-1, bh-1), round(bh*0.9), fill=255)
    g = g.convert('RGBA'); g.putalpha(bm)
    base.alpha_composite(g)
    bd = ImageDraw.Draw(base)
    bd.rectangle((lx, 0, lx+lw-1, max(1, round(3*k))), fill=(70, 72, 78))           # hinge line
    fn_w, fn_h = round(210*k), max(2, round(9*k))
    bd.rounded_rectangle(((bw-fn_w)//2, -fn_h, (bw+fn_w)//2, fn_h), fn_h, fill=(150, 153, 159))  # finger notch
    dev.alpha_composite(base, (0, by))
    return dev, (0, 0, W, H), ro

def ipad_landscape(screen, sw):
    """iPad mini (8th gen)-style tablet in landscape around a 1133x744pt screen at sw px wide.
    Our own drawing: black glass border, aluminium edge, front camera and top/volume buttons on the left short edge."""
    k = sw / 1133
    sh_ = round(744 * k)
    screen = screen.resize((sw, sh_), Image.LANCZOS)
    bez, band, btn = round(30*k), max(2, round(3*k)), max(2, round(3*k))
    rs = round(22*k); rb = rs + bez; ro = rb + band
    fw, fh = sw + 2*(bez+band), sh_ + 2*(bez+band)
    W, H = fw + btn, fh
    dev = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(dev)
    # buttons on the left (portrait top) edge: top button near the top, volume pair below
    def button(y0, y1):
        d.rounded_rectangle((0, round(y0*k)+bez+band, btn + round(4*k), round(y1*k)+bez+band), round(2*k), fill=(150, 153, 159))
    button(70, 140)    # top button (Touch ID)
    button(185, 235)   # volume up
    button(250, 300)   # volume down
    metal = [(0, (126, 129, 135)), (0.5, (176, 179, 184)), (1, (126, 129, 135))]
    m = Image.new('L', (fw, fh), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, fw-1, fh-1), ro, fill=255)
    body = hgrad(fh, fw, metal).rotate(90, expand=True).convert('RGBA'); body.putalpha(m)
    dev.alpha_composite(body, (btn, 0))
    d.rounded_rectangle((btn, 0, btn+fw-1, fh-1), ro, outline=(98, 101, 107), width=max(1, round(.8*k)))
    d.rounded_rectangle((btn+band, band, btn+fw-1-band, fh-1-band), rb, fill=(8, 8, 10))
    dev.alpha_composite(rounded(screen, rs), (btn+band+bez, band+bez))
    # front camera centred in the left bezel
    cx, cy, cr = btn+band+bez//2, fh//2, max(2, round(4.5*k))
    d.ellipse((cx-cr, cy-cr, cx+cr, cy+cr), fill=(26, 28, 34))
    d.ellipse((cx-cr//2, cy-cr//2, cx+cr//2, cy+cr//2), fill=(40, 46, 62))
    return dev, (btn, 0, btn+fw, fh), ro

W, H = 1500*S, 1000*S
bg = Image.new('RGBA', (W, H), (236, 238, 241, 255))
glow = Image.new('L', (W, H), 0)
ImageDraw.Draw(glow).ellipse((-300*S, -300*S, 900*S, 700*S), fill=255)
bg = Image.composite(Image.new('RGBA', (W, H), (246, 247, 249, 255)), bg, glow.filter(ImageFilter.GaussianBlur(220*S)))

# 1. light home (back) on a MacBook Pro 14-inch
hl, kh = load_css(f'{R}/home-light.jpg', 860)
scr1 = hl.crop((0, 0, hl.size[0], round(860 * 982 / 1512 * kh)))
lap, (lx0, ly0, lx1, ly1), lro = macbook(scr1, 860*S)
lx, ly = 36*S, 34*S
shadow(bg, (lx+lx0+8*S, ly+ly0, lx+lx1-8*S, ly+ly1), 16*S, 18*S, 4*S, 34)
shadow(bg, (lx+lx0+20*S, ly+ly0, lx+lx1-20*S, ly+ly1), 16*S, 40*S, 22*S, 40)
bg.alpha_composite(lap, (lx, ly))
# 2. dark code page on an iPad mini in landscape (front)
cd, kc = load_css(f'{R}/code-dark.jpg', 860)
scr2 = cd.crop((0, 0, cd.size[0], round(860 * 744 / 1133 * kc)))
tab, (tx0, ty0, tx1, ty1), tro = ipad_landscape(scr2, 760*S)
tx, ty = 104*S, H - 30*S - tab.size[1]
shadow(bg, (tx+tx0, ty+ty0, tx+tx1, ty+ty1), tro, 20*S, 6*S, 46)
shadow(bg, (tx+tx0, ty+ty0, tx+tx1, ty+ty1), tro, 46*S, 26*S, 50)
bg.alpha_composite(tab, (tx, ty))

# 3. phone
ph, kp = load_css(f'{R}/phone-dark.jpg', 440)
scr = Image.new('RGB', (ph.size[0], round(956*kp)), (29, 30, 32))
scr.paste(ph.crop((0, 0, ph.size[0], min(ph.size[1], scr.size[1]))), (0, 0))
dev, (bx0, by0, bx1, by1), ro = iphone(scr, 322*S)
px = W - 70*S - dev.size[0]; py = 200*S
shadow(bg, (px+bx0, py+by0, px+bx1, py+by1), ro, 20*S, 6*S, 50)
shadow(bg, (px+bx0, py+by0, px+bx1, py+by1), ro, 46*S, 28*S, 54)
bg.alpha_composite(dev, (px, py))

# 4. logo lockup, top right, aligned to the phone body
lw = 300*S
lg = logo('lockup', lw, (29, 30, 32))
bg.alpha_composite(lg, (px + bx1 - lw - 2*S, 62*S))

bg.convert('RGB').resize((1500, 1000), Image.LANCZOS).save(f'{O}/screenshot.png', optimize=True)

# thumbnail: same page, light left / dark right, cut at the centre; logo in a top strip
BAND = 84*S
def split_crop(src):
    im, k = load_css(src, 960)
    x0, x1 = 34, 926
    y1 = (x1-x0) * (600*S - BAND) / (900*S)
    return im.crop(tuple(round(v*k) for v in (x0, 0, x1, y1)))
L = split_crop(f'{R}/split-light.jpg'); D = split_crop(f'{R}/split-dark.jpg')
pg = L.copy(); half = L.size[0]//2
pg.paste(D.crop((half, 0, D.size[0], D.size[1])), (half, 0))
pg = pg.resize((900*S, 600*S - BAND), Image.LANCZOS)
t = Image.new('RGBA', (900*S, 600*S), (255, 255, 255, 255))
ImageDraw.Draw(t).rectangle((450*S, 0, 900*S, 600*S), fill=(29, 30, 32))
t.paste(pg, (0, BAND))
ImageDraw.Draw(t).rectangle((450*S-S, 0, 450*S+S-1, 600*S), fill=(128, 134, 145))
# lockup straddling the split: jackal on the light half, wordmark on the dark half
lw = 204*S
a = logo('lockup', lw, (0, 0, 0)).getchannel('A')
cut = round(lw*0.30)            # gap between mark and wordmark
lx, ly = 450*S - cut, 20*S
ink = Image.new('RGBA', a.size, (29, 30, 32, 255)); ink.putalpha(a)
paper = Image.new('RGBA', a.size, (236, 237, 239, 255)); paper.putalpha(a)
t.alpha_composite(ink.crop((0, 0, cut, a.size[1])), (lx, ly))
t.alpha_composite(paper.crop((cut, 0, a.size[0], a.size[1])), (450*S, ly))
t.convert('RGB').resize((900, 600), Image.LANCZOS).save(f'{O}/tn.png', optimize=True)
