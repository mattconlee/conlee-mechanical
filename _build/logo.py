# Generates Conlee Mechanical logo SVGs with outlined lettering.
import math, io, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
FONT=os.path.join(ROOT,'assets/fonts/hanken-var.woff2')
OUT=os.path.join(ROOT,'assets/brand')+'/'
def inst(w):
    f=TTFont(FONT); return instantiateVariableFont(f,{'wght':w})
F800=inst(780); F600=inst(600)
def text_path(font,txt,size,x,y,track=0):
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm; s=size/upm
    hmtx=font['hmtx']; d=[]; cx=x
    for ch in txt:
        g=cmap[ord(ch)]; pen=SVGPathPen(gs)
        tp=TransformPen(pen,(s,0,0,-s,cx,y)); gs[g].draw(tp); d.append(pen.getCommands())
        cx+=hmtx[g][0]*s+track
    return ' '.join(d), cx-track-x
def width(font,txt,size,track=0):
    return text_path(font,txt,size,0,0,track)[1]

def P(cx,cy,r,deg): a=math.radians(deg); return (cx+r*math.cos(a), cy-r*math.sin(a))
def mark(cx=32,cy=32,s=1.0,pipe='#fff',flange='#C2652A'):
    # Hairpin "C": outer arc + return bend + inner arc, open to the right, flanged ends.
    R1,R2,SW=24.5*s,11*s,7.6*s; A=40
    o1=P(cx,cy,R1,A); o2=P(cx,cy,R1,-A); i1=P(cx,cy,R2,A); i2=P(cx,cy,R2,-A)
    rb=math.dist(o1,i1)/2
    f=lambda p:f'{p[0]:.2f} {p[1]:.2f}'
    d=(f'M{f(o2)} A{R1:.2f} {R1:.2f} 0 1 1 {f(o1)} '
       f'A{rb:.2f} {rb:.2f} 0 0 1 {f(i1)} '
       f'A{R2:.2f} {R2:.2f} 0 1 0 {f(i2)}')
    out=[f'<path d="{d}" fill="none" stroke="{pipe}" stroke-width="{SW:.2f}" stroke-linejoin="round"/>']
    # flanges: radial bars just past each open end
    for r,ang in ((R1,-A),(R2,-A)):
        a=-A-math.degrees(1.5*s/r)  # flange covers pipe end
        p1=P(cx,cy,r-SW*0.74,a); p2=P(cx,cy,r+SW*0.74,a)
        out.append(f'<path d="M{f(p1)} L{f(p2)}" stroke="{flange}" stroke-width="{4.2*s:.2f}" stroke-linecap="butt"/>')
    return ''.join(out)

COP='#C2652A'; INK='#0F2C35'
def lockup(fname,pipe,word,sub,flange=COP,bg=None):
    W1=width(F800,'CONLEE',40,1.2); 
    sub_size=12.6; tr=(W1-width(F600,'MECHANICAL',sub_size,0))/9
    x0=78; p1,_=text_path(F800,'CONLEE',40,x0,38.5,1.2); p2,_=text_path(F600,'MECHANICAL',sub_size,x0+0.4,60,tr)
    Wt=x0+W1+4
    bgr=f'<rect width="{Wt:.0f}" height="64" fill="{bg}"/>' if bg else ''
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {Wt:.0f} 64" width="{Wt:.0f}" height="64" role="img" aria-label="Conlee Mechanical">{bgr}{mark(32,32,1,pipe,flange)}<path d="{p1}" fill="{word}"/><path d="{p2}" fill="{sub}"/></svg>'
    open(OUT+fname,'w').write(svg); return Wt
w=lockup('conlee-logo.svg',INK,INK,'#5B7580')
lockup('conlee-logo-reverse.svg','#FFFFFF','#FFFFFF','#B9C8CE')
lockup('conlee-logo-mono.svg','#0B1A1F','#0B1A1F','#0B1A1F',flange='#0B1A1F')
print('lockup width',w)
# mark only
open(OUT+'conlee-mark.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">{mark(32,32,1,INK,COP)}</svg>')
open(OUT+'conlee-mark-reverse.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">{mark(32,32,1,"#fff",COP)}</svg>')
open(OUT+'favicon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="{INK}"/>{mark(32,32,.86,"#fff",COP)}</svg>')
# stacked
W1=width(F800,'CONLEE',34,1.0); trs=(W1-width(F600,'MECHANICAL',10.8))/9
Ws=max(W1,64)+8; cx=Ws/2
p1,_=text_path(F800,'CONLEE',34,cx-W1/2,104,1.0); p2,_=text_path(F600,'MECHANICAL',10.8,cx-W1/2+0.3,124,trs)
for fn,pipe,word,sub in (('conlee-logo-stacked.svg',INK,INK,'#5B7580'),('conlee-logo-stacked-reverse.svg','#fff','#fff','#B9C8CE')):
    open(OUT+fn,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {Ws:.0f} 130" width="{Ws:.0f}" height="130" role="img" aria-label="Conlee Mechanical"><g transform="translate({cx-32:.2f} 4)">{mark(32,32,1,pipe,COP)}</g><path d="{p1}" fill="{word}"/><path d="{p2}" fill="{sub}"/></svg>')
# inline mark snippet for header use (currentColor pipe)
open(os.path.join(HERE,'mark_inline.txt'),'w').write(mark(32,32,1,'currentColor','var(--copper)'))
# wordmark paths for inline header logo (currentColor)
p1,_=text_path(F800,'CONLEE',40,78,38.5,1.2); sub_size=12.6; tr=(width(F800,'CONLEE',40,1.2)-width(F600,'MECHANICAL',sub_size,0))/9; p2,_=text_path(F600,'MECHANICAL',sub_size,78.4,60,tr)
open(os.path.join(HERE,'logo_inline.txt'),'w').write(f'<svg class="logo" viewBox="0 0 {w:.0f} 64" aria-hidden="true">{mark(32,32,1,"currentColor","var(--copper)")}<path d="{p1}" fill="currentColor"/><path class="logo-sub" d="{p2}"/></svg>')
