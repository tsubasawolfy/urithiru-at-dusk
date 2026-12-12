"""Recreate the dimensioned diagram or inspect the tower layout without Blender.
Run python scripts/tower_study.py --svg previews/layout.svg.
The diagram models the principal masses only. It omits ridge profiles and stone trim.
"""
import argparse
from pathlib import Path
from math import acos, cos, degrees, pi, sqrt

RADII = (380., 330., 240., 195., 165., 138., 118., 98., 82., 60.)
WEST = (95., 90., 80., 74., 68., 62., 58., 54., 51., 60.*cos(pi/5))
FLOOR = 15 * 0.3048
TIER = 18 * FLOOR

def rows():
    for i,(r,s) in enumerate(zip(RADII, WEST),1):
        yield i, i*TIER, r, s, 360-2*degrees(acos(s/r))

def diagram():
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 710" width="1200" height="710" role="img" aria-labelledby="title desc">',
           '<title id="title">Urithiru model plan and south elevation</title>',
           '<desc id="desc">The tower has ten arcs with offset centres. Two wings reach tier eight beside the east window.</desc>',
           '<rect width="1200" height="710" fill="#101f2d"/>',
           '<g font-family="Segoe UI, Arial, sans-serif" fill="#ecede9">']
    def label(x,y,t,size=17,color='#e7e6df',anchor='start'):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{t}</text>')
    def line(x,y,u,v,c='#547184',dash='none'):
        svg.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-dasharray="{dash}" stroke-width="1.25"/>')
    def box(x,y,w,h,c,s):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{s}" stroke-width="1.55"/>')
    amber,ice,blue='#f2bd75','#afdbed','#68bad7'
    label(42,46,'URITHIRU    /    V14     •     MASSING STUDY',17,amber)
    label(1159,46,'MODEL DIMENSIONS IN METRES',15,ice,'end')
    line(42,68,1159,68)
    label(42,110,'01    Plan',25)
    label(655,110,'02    From the south',25)
    label(537,108,'N ↑      E →',16,ice,'end')
    label(1156,108,'WEST     →     EAST',16,ice,'end')
    line(597,94,597,625,'#345263')
    # Continuous floor arcs, trimmed at X=0. SVG uses a downward Y axis.
    k=.602
    x,y=409,370
    for i,z,r,s,arc in rows():
        d=sqrt(r*r-s*s)*k
        R=r*k
        color=amber if i==10 else '#96bdd3'
        svg.append(f'<path d="M{x} {y-d:.2f} A{R:.2f} {R:.2f} 0 1 0 {x} {y+d:.2f} Z" stroke="{color}" stroke-width="1.65" fill="#172e40"/>')
    for sign in [-1,1]:
        cy=y+61*k*sign
        cr=26*k
        svg.append(f'<path d="M{x} {cy-cr} H{x+36*k} a{cr} {cr} 0 0 1 0 {2*cr} H{x} Z" stroke="{amber}" fill="#624d39" stroke-width="1.8"/>')
    line(71,y,x+69,y,'#7291a3','5 5')
    line(x,134,x,600,blue,'5 5')
    line(x+3,y-18,x+3,y+18,blue)
    line(x+6,y-18,x+6,y+18,blue)
    for j in [0,9]:
        svg.append(f'<circle cx="{x-k*WEST[j]}" cy="{y}" r="3.6" fill="{amber}"/>')
    line(356,343,175,207,amber)
    label(45,195,'288° crown arc',18,amber)
    line(448,334,478,299,amber)
    label(460,285,'Wings',17,amber)
    label(420,152,'X = 0',16,blue)
    label(42,370-10,'W',17,ice)
    line(45,600,45+100*k,600,ice)
    for u in [45,45+100*k]:line(u,595,u,605,ice)
    label(45,626,'100 m',15,ice)
    # A projected south elevation. The near wing obscures its mirror.
    x0,y0,q=985,608,.55
    for i,z,r,s,arc in rows():
        e=y0-q*z
        box(x0-(r+s)*q,e,(r+s)*q,TIER*q,'#1c3649',ice)
        label(x0-(r+s)*q-13,e+28,f'{i:02}',15,ice,'end')
    box(x0,y0-8*TIER*q,62*q,8*TIER*q,'#624d39',amber)
    line(651,y0,1157,y0)
    for number,title,c in [(10,'822.96 m',ice),(8,'658.37 m',amber)]:
        h=y0-number*TIER*q
        line(x0+((number==8)*62*q),h,1157,h,c,'4 4')
        label(1157,h-8,title,17,c,'end')
    label(1158,436,'East wings',16,amber,'end')
    line(1020,447,1157,447,amber)
    label(1158,627,'Z = 0',15,ice,'end')
    line(42,651,1159,651)
    label(42,687,'Ten tiers  /  18 floors per tier  /  4.572 m floor pitch',17)
    label(1158,687,'Interpretive geometry  ·  ridges and ornament omitted',16,ice,'end')
    return '\n'.join(svg+['</g></svg>'])+'\n'

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--svg',type=Path,help='Write a plan and elevation to this SVG path')
    args=p.parse_args()
    print('Tier    Roof (m)   Radius (m)   Centre west (m)   Arc (degrees)')
    for i,z,r,s,arc in rows():
        print(f'{i:>4}    {z:8.3f}   {r:10.2f}   {s:15.3f}   {arc:13.2f}')
    if args.svg:
        args.svg.write_text(diagram(),encoding='utf-8')
