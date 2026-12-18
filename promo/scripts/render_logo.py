# Render the traced logo SVGs to black alpha masks used by compose.py.
import sys, cairosvg
R = sys.argv[1]
for n in ['lockup', 'stacked', 'mark']:
    s = open(f'{R}/logo-{n}.svg').read().replace('currentColor', '#000')
    cairosvg.svg2png(bytestring=s.encode(), write_to=f'{R}/logo-{n}-k.png', output_width=1600)
