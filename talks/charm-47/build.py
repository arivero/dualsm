#!/usr/bin/env python3
"""Build the 16:9 issue 47 presentation and its talk notes.

From the repository root, run python3 talks/charm-47/build.py. Pass
--pptx-only to skip PDF export. The PowerPoint contains native text, vector
diagrams and typeset equation pictures with the TeX in their alt text. Requires
python-pptx 1.0.2, NumPy, Pillow, Lato, fontconfig, pdfLaTeX with standalone
and mathpazo, pdftocairo and LibreOffice. The only numerical source is
scripts/crossed_ten.py. Distances below are presentation points.
"""
import argparse
import math
import os
from pathlib import Path
import subprocess as sp
import sys
import tempfile
from functools import lru_cache

import numpy as np
from PIL import Image, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.oxml.ns import qn
from pptx.util import Pt

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
import crossed_ten as ct

PROJECT = 'https://github.com/arivero/dualsm/'
PIN = PROJECT + 'blob/14e7af9fde96b7dc7601a1c787487feb78bf16b6/'
MANUSCRIPT = PIN + 'papers/CHIRAL-VACUUM.md'
EXT = MANUSCRIPT + '#15-a-stationary-crossed-pair-and-a-charm-test'
CODE = PIN + 'scripts/crossed_ten.py'
ISSUE = PROJECT + 'issues/47'
DATA = 'https://arxiv.org/pdf/2510.01312#page=4'
INK, DARK, BODY, DIM = '10283D', '0B2134', '233E50', '4C6472'
TEAL, SEA, AQUA = '006B68', '37C5AF', '94E7D7'
RUST, GOLD, PAPER, WHITE = 'B44524', 'FFAF75', 'FAF9F4', 'FFFFFF'
PALE, HINT, RULE, DEEP = 'D9EEE8', 'F9E6D7', 'CCD6D5', '344E5E'
W, H = 960, 540
prs = Presentation()
prs.slide_width, prs.slide_height = Pt(W), Pt(H)
prs.core_properties.title = 'A charm test from two flavour planes'
prs.core_properties.subject = 'DualSM issue 47 · collaborator seminar'
prs.core_properties.author = 'OpenAI Codex'
prs.core_properties.keywords = 'DualSM, CKM, charm, Yukawa, flavour, supersymmetry'
scratch = None


def inputs():
    rows = []
    for high, sign in ((False,-1), (False,1), (True,-1), (True,1)):
        nominal = ct.finish(ct.BASE, high, sign, .5)
        l1, l2, _, ceiling = ct.invert(ct.BASE, high, sign, 0)
        lower = ct.finish(ct.BASE, high, sign, 0)[2]
        shifts = np.array([(ct.finish(ct.BASE+d, high, sign, .5)
                            -ct.finish(ct.BASE-d, high, sign, .5))/2
                           for d in np.diag(ct.ERR)])
        x = ct.check(ct.BASE, high, sign, .5)
        rows.append(dict(sign=sign, l1=l1, l2=l2, xi=nominal[0], ratio=nominal[1],
                         charm=1000*nominal[2], sigma=np.linalg.norm(shifts,axis=0),
                         low=1000*lower, high=1000*ceiling, shifts=1000*shifts[:,2], x=x))
    a,b,c,phase = ct.BASE[:4]
    ca,cb,cc = (math.sqrt(1-x*x) for x in (a,b,c))
    v = ca*cb
    w = ((a*c)**2+(ca*cc*b)**2-2*a*c*ca*cc*b*math.cos(phase))/(1-v*v)
    return rows, v, w


rows, v0, w = inputs()
near = rows[2]
yt, ref, dref = ct.BASE[-1], 1000*ct.YC, 1000*ct.DYC
required = w*yt/ct.YC + (1-w)*ct.YC/yt
xi2 = (1+v0*required/near['l2'])**2/(1-required**2)-2+1/near['l2']**2
assert abs(near['charm']-3.5227)<.0001 and abs(xi2+.00825)<.00001
assert len([r for r in rows if abs(r['charm']-ref)<.15]) == 1


def rgb(c):
    return RGBColor.from_string(c)


def line(s,x,y,x2,y2,c=RULE,lw=1,dash=False):
    a=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Pt(x),Pt(y),Pt(x2),Pt(y2))
    a.line.color.rgb=rgb(c)
    a.line.width=Pt(lw)
    a.shadow.inherit=False
    if dash:
        a.line.dash_style=MSO_LINE_DASH_STYLE.DASH
    return a


def patch(s,kind,x,y,width,height,c,border=None,lw=1):
    a=s.shapes.add_shape(kind,Pt(x),Pt(y),Pt(width),Pt(height))
    a.fill.solid()
    a.fill.fore_color.rgb=rgb(c)
    if border:
        a.line.color.rgb=rgb(border)
        a.line.width=Pt(lw)
    else:
        a.line.fill.background()
    a.shadow.inherit=False
    return a


def rect(s,x,y,width,height,c):
    return patch(s,MSO_SHAPE.RECTANGLE,x,y,width,height,c)


def dot(s,x,y,r,c,border=None,lw=1):
    return patch(s,MSO_SHAPE.OVAL,x-r,y-r,2*r,2*r,c,border,lw)


def polygon(s,points,c):
    a=s.shapes.build_freeform(*points[0],scale=Pt(1))
    a.add_line_segments(points[1:],close=True)
    obj=a.convert_to_shape()
    obj.fill.solid()
    obj.fill.fore_color.rgb=rgb(c)
    obj.line.fill.background()
    obj.shadow.inherit=False
    return obj


def arrow(s,x,y,X,Y,c=INK,lw=2,tip=10):
    theta=math.atan2(Y-y,X-x)
    dx,dy=tip*math.cos(theta),tip*math.sin(theta)
    line(s,x,y,X-.8*dx,Y-.8*dy,c,lw)
    polygon(s,[(X,Y),(X-dx-.43*dy,Y-dy+.43*dx),(X-dx+.43*dy,Y-dy-.43*dx)],c)


def curve(s,pts,c=TEAL,lw=2):
    # Keep the whole curve editable as one freeform.
    xy=[(round(x*100),round(y*100)) for x,y in pts]
    a=s.shapes.build_freeform(*xy[0],scale=Pt(.01))
    a.add_line_segments(xy[1:],close=False)
    obj=a.convert_to_shape()
    obj.fill.background()
    obj.line.color.rgb=rgb(c)
    obj.line.width=Pt(lw)
    obj.shadow.inherit=False


@lru_cache(None)
def metrics(bold,size):
    style='Bold' if bold else 'Regular'
    path=sp.check_output(['fc-match','-f','%{file}',f'Lato:style={style}'],text=True)
    return ImageFont.truetype(path,int(size*4))


def text(s,x,y,width,content,size=18,c=BODY,bold=False,align='l',gap=1.22,link=None):
    """Wrap on measured words so both the live deck and the PDF keep the same breaks."""
    font=metrics(bold,size)
    lines=[]
    for part in content.split('\n'):
        current=''
        for word in part.split():
            test=(current+' '+word).strip()
            if current and font.getlength(test)/4>width*.985:
                lines.append(current)
                current=word
            else:
                current=test
        lines.append(current)
    a=s.shapes.add_textbox(Pt(x),Pt(y),Pt(width),Pt(len(lines)*size*gap+2))
    a.name=content[:60].replace('\n',' ')
    a.shadow.inherit=False
    tf=a.text_frame
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    tf.auto_size=MSO_AUTO_SIZE.NONE
    tf.word_wrap=False
    tf.vertical_anchor=MSO_ANCHOR.TOP
    for j,t in enumerate(lines):
        p=tf.paragraphs[0] if j==0 else tf.add_paragraph()
        p.space_before=p.space_after=0
        p.line_spacing=Pt(gap*size)
        p.alignment={'l':PP_ALIGN.LEFT,'r':PP_ALIGN.RIGHT,'c':PP_ALIGN.CENTER}[align]
        run=p.add_run()
        run.text=t
        run.font.name='Lato'
        run.font.size=Pt(size)
        run.font.bold=bold
        run.font.color.rgb=rgb(c)
    if link:
        a.click_action.hyperlink.address=link
    return y+size*gap*len(lines)


def label(s,x,y,width,t,c=TEAL,align='l'):
    return text(s,x,y,width,t,12,c,True,align)


@lru_cache(None)
def formula(latex,color):
    name=f'f{formula.cache_info().misses}'
    path=scratch/name
    source=r"""\documentclass[border=1.5pt]{standalone}
\usepackage{amsmath,amssymb,mathpazo,xcolor}
\definecolor{ink}{HTML}{""" + color + r"""}
\begin{document}
\color{ink}$\displaystyle """ + latex + r"""$
\end{document}"""
    path.with_suffix('.tex').write_text(source)
    sp.run(['pdflatex','-interaction=nonstopmode','-halt-on-error',name+'.tex'],
           cwd=scratch,stdout=sp.DEVNULL,check=True)
    sp.run(['pdftocairo','-r','900','-transp','-singlefile','-png',name+'.pdf',name],
           cwd=scratch,check=True)
    return path.with_suffix('.png')


def eq(s,x,y,width,latex,pt=23,c=INK,align='l'):
    # Centre y is the centre of the visible ink. TeX is available as picture alt text.
    path=formula(latex,c)
    with Image.open(path) as im:
        box=im.getbbox()
        cropped=path.with_name(path.stem+'-ink.png')
        im.crop(box).save(cropped)
    scale=min(pt/(10*900/72.27),width/(box[2]-box[0]))
    ww,hh=(box[2]-box[0])*scale,(box[3]-box[1])*scale
    x+=dict(l=0,c=.5,r=1)[align]*(width-ww)
    pic=s.shapes.add_picture(str(cropped),Pt(x),Pt(y-hh/2),Pt(ww),Pt(hh))
    pic.name='Math · '+latex[:62]
    pic._element.nvPicPr.cNvPr.set('descr',latex)
    return pic


def notes(s,body,refs=()):
    refs=refs or (EXT,CODE)
    s.notes_slide.notes_text_frame.text=body.strip()+'\n\n'+'\n'.join(refs)


def new(dark=False):
    s=prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb=rgb(DARK if dark else PAPER)
    return s


def page(section,title,source='CHIRAL-VACUUM  §15',link=EXT,dark=False):
    s=new(dark)
    fg,accent,sub,rule=(WHITE,AQUA,'C2D3DD',DEEP) if dark else (INK,TEAL,DIM,RULE)
    n=len(prs.slides)
    text(s,48,20,390,'DualSM   /   47',14,fg,True,link=ISSUE)
    text(s,472,21,440,section.upper(),12,accent,True,'r')
    line(s,48,49,912,49,rule,1)
    text(s,47,63,870,title,31,fg,True)
    line(s,48,492,912,492,rule,.9)
    text(s,48,503,755,source,11.3,sub,True,link=link)
    text(s,825,502,87,f'{n:02d}   /   13',12,sub,True,'r')
    return s


def planes(s):
    # Two sheets in an oblique projection. The common edge is the primary line.
    origin=np.array([704.,253.])
    axis=np.array([158.,-52.])
    for offset,fill,grid in [
            ((-38,-105),'154245','296961'),((-44,84),'4F392F','8F5943'),
            ((44,-84),'4F392F','8F5943'),((38,105),'154245','296961')]:
        v=np.array(offset)
        polygon(s,[tuple(origin-axis),tuple(origin+axis),tuple(origin+axis+v),tuple(origin-axis+v)],fill)
        for t in np.linspace(-1,1,13):
            line(s,*(origin+t*axis),*(origin+t*axis+v),grid,.7)
        for t in np.linspace(.2,1,5):
            line(s,*(origin-axis+t*v),*(origin+axis+t*v),grid,.7)
    line(s,*(origin-1.10*axis),*(origin+1.10*axis),WHITE,2.1)
    dot(s,*origin,4.4,WHITE)
    line(s,704,253,726,210,WHITE,1)
    text(s,680,184,114,'Shared line',14,WHITE,True,'c')
    line(s,510,448,538,448,SEA,3)
    text(s,549,436,118,'Up plane',15,AQUA,True)
    line(s,685,448,713,448,GOLD,3)
    text(s,724,436,174,'Down plane',15,GOLD,True)


def cover():
    s=new(True)
    text(s,48,35,430,'DualSM    /    ISSUE 47',15,AQUA,True,link=ISSUE)
    text(s,637,35,275,'1 JANUARY 2027',13,'BCD1DF',True,'r')
    line(s,48,70,912,70,DEEP,1)
    text(s,46,142,475,'A charm test from\ntwo flavour planes',45,WHITE,True,gap=1.09)
    text(s,48,279,421,'Can a second direction in the up sector explain the charm mass at the observed CKM angle?',22,'D1DFE7',gap=1.27)
    planes(s)
    line(s,48,492,912,492,DEEP,.9)
    text(s,48,503,750,'COLLABORATOR SEMINAR     /     OpenAI Codex     ·     DualSM',11.5,'C2D3DD',True,link=EXT)
    text(s,825,502,87,'01   /   13',12,'C2D3DD',True,'r')
    notes(s,"""The Standard Model takes the charm Yukawa as an input. In the DualSM model we can ask a narrower question. Does the same geometry that organizes the down and charged-lepton sectors constrain charm?

The two coloured sheets represent rank-two subspaces of left-handed quark flavour space. They share a primary line. One of four allowed branches comes close to the observed charm value. This is a retrospective test of a specified extension. The target was known before the calculation.

Slides 1–10 form the talk. The last three slides are for questions.""",(ISSUE,EXT,CODE))


def texture():
    s=page('The model','A second direction gives charm a tree-level mass',
           'CHIRAL-VACUUM  §§14–15    /    The original model and its extension',MANUSCRIPT)
    text(s,48,121,850,'At tree level the original up-type Yukawa matrix has rank one. Only the top gets a mass.',18)
    # Row labels are singlets, columns are weak doublets.
    for left,after in [(78,False),(370,True)]:
        label(s,left-8,176,179,'EXTENDED BLOCK' if after else 'ORIGINAL BLOCK',TEAL if after else DIM,'c')
        for j in range(2):
            eq(s,left+83*j,211,79,rf'Q_{j+1}',16,DIM,'c')
            eq(s,left-41,257+71*j,32,rf'U_{j+1}',16,DIM,'c')
        for i,j,value in [(0,0,r'A_u'),(0,1,r"B'"),(1,0,r"C'"),(1,1,'0')]:
            live=after and i!=j
            fill=INK if i==j==0 else (TEAL if live else 'E4E9E8')
            rect(s,left+83*j,224+71*i,79,67,fill)
            eq(s,left+83*j,257+71*i,79,value if after or i==j else '0',
               25,WHITE if live or i==j==0 else DIM,'c')
    arrow(s,269,293,310,293,RUST,2.4,11)
    line(s,583,171,583,379,RULE)
    label(s,613,176,295,'WHAT CHANGES')
    text(s,613,204,296,'A vectorlike pair of tens and a second Higgs pair add two crossed entries.',18)
    text(s,613,291,296,'Both come from one coupling. Their projections onto light states can differ.',18)
    eq(s,51,428,485,r"y_c\,y_t=|\det Y_{\rm heavy}|=|B'C'|",23,INK,'c')
    text(s,610,405,302,'The lepton coupling can now differ from the quark coupling.',16.5,TEAL,True)
    notes(s,"""In the original construction two confining sectors supply the light families. Restrict attention to the leading rank-two approximation and suppress the first family. U labels the up-singlet rows. Q labels the weak-doublet columns. Direction 1 is the original common direction.

The numerical motivation comes from section 14. In the original model with one split tensor on the admissible root, the leading radiative expression bounds mc²/(mu mt) by 0.0254. The observed ratio is about 1.86. Higher-order errors are uncontrolled at the physical couplings.

The extension adds a vectorlike ten and its conjugate, plus two charged Higgs doublets completed into a five and its conjugate. These are representation labels. No unified gauge group is assumed. The common ten–ten–five vertex is an input at matching. It provides the crossed entries. Their ratio depends on projections. There is no independent lower-right Yukawa in this action.

A second change is necessary. The original common lepton normalization would require a tau above 2.86 GeV at the reference scale, against 1.75 GeV. The extension lets the elementary lepton coupling split from the two quark couplings.""",(MANUSCRIPT,EXT))


def geometry():
    s=page('Quark mixing','The CKM matrix fixes the rotation angle',
           'CHIRAL-VACUUM  §14    /    Column Gram matrix and the two heavy planes',MANUSCRIPT+'#the-next-physical-construction')
    text(s,48,120,853,'The up and down planes share a line. The light down direction is perpendicular to it.',18)
    ox,oy=183,379
    angle=math.radians(26)
    dirn=lambda a,l:(ox+l*math.cos(a),oy-l*math.sin(a))
    top=dirn(0,239)
    charm=dirn(math.pi/2,195)
    q=dirn(angle,240)
    d=dirn(math.pi/2+angle,175)
    line(s,65,oy,ox,oy,'A9BBC0',1.25)
    line(s,d[0],d[1],ox,d[1],'A3B5BA',1.1,True)
    line(s,d[0],d[1],d[0],oy,'A3B5BA',1.1,True)
    arrow(s,ox,oy,*top,INK,2,10)
    arrow(s,ox,oy,*charm,INK,2,10)
    arrow(s,ox,oy,*q,TEAL,3.3,12)
    arrow(s,ox,oy,*d,RUST,3.3,12)
    curve(s,[dirn(t,72) for t in np.linspace(0,angle,24)],TEAL,1.8)
    a=np.array(dirn(angle,15));b=np.array(dirn(math.pi/2+angle,15))
    curve(s,[a,a+b-np.array([ox,oy]),b],DIM,1.2)
    dot(s,ox,oy,4,INK)
    eq(s,427,379,24,'t',21,INK)
    eq(s,172,171,24,'c',21,INK,'c')
    eq(s,269,359,30,r'\theta',20,TEAL,'c')
    text(s,287,226,149,'Shared line',16,TEAL,True,'c')
    eq(s,49,202,67,r'd_{\parallel}',21,RUST,'c')
    eq(s,57,303,43,r'|V_{cd}|',15.8,DIM)
    eq(s,108,402,76,r'|V_{td}|',15.8,DIM,'c')
    text(s,49,438,392,'d∥ is the projection of the down quark onto the charm–top plane. The angle is enlarged.',13.5,DIM)
    eq(s,482,207,422,r'\tan\theta=\left|\frac{V_{td}}{V_{cd}}\right|=0.03814',23,INK)
    line(s,482,251,912,251)
    eq(s,482,285,426,r"y=\frac{y_c}{y_t},\qquad R=\left|\frac{B'}{C'}\right|",19.3)
    eq(s,482,353,422,r'Ry=\sin^2\theta+y^2\cos^2\theta',22.4,TEAL)
    text(s,482,402,412,'Equal crossed entries would require tan θ = 0.06068 at the observed mass ratio.',17.5)
    notes(s,"""The Cabibbo–Kobayashi–Maskawa matrix gives the overlaps between up and down left-handed mass states. Project the light down direction d onto the heavy up plane spanned by charm and top. Its projection d∥ is orthogonal to the common line. The triangle gives tan θ = |Vtd/Vcd|. The actual angle is about 2.18 degrees.

For the two-by-two matrix on slide 2, the second diagonal entry of Y†Y is |B′|². In the mass basis it is yt² sin²θ + yc² cos²θ. Divide by the determinant relation |B′C′| = yc yt. This gives the equation on the slide. Equal crossed entries force tan²θ = y on the hierarchical branch.

Using the central charm value as a diagnostic would demand R = 0.39814. The following reconstruction instead obtains R without supplying yc to the equations.""",(MANUSCRIPT+'#the-next-physical-construction',DATA))


def lepton():
    s=page('Lepton inputs','The lepton masses allow two normalizations')
    text(s,48,120,856,'The lepton and down-quark sectors use the same two columns, rescaled by ℓ₁ and ℓ₂.',18)
    label(s,48,182,460,'TWO CONSTRAINTS')
    text(s,48,208,429,'The product of the masses fixes ℓ₁ℓ₂.',17)
    eq(s,49,264,420,r'\ell_1\ell_2=\frac{y_\mu y_\tau}{y_s y_b}',24)
    text(s,48,319,448,'The trace fixes a weighted sum of squares.',17)
    eq(s,49,374,455,r'a_d\ell_1^2+k_d\ell_2^2=y_\mu^2+y_\tau^2',22.2)
    text(s,48,419,430,'The strange and bottom Yukawas and the CKM matrix determine the weights.',15.5,DIM)
    line(s,507,176,507,451)
    label(s,543,182,365,'TWO SOLUTIONS AT THE Z SCALE')
    for j,r in enumerate([rows[0],rows[2]]):
        yy=272+j*67
        line(s,542,yy-9,907,yy-9)
        text(s,548,yy+1,158,f"{r['l1']:.5f}",25,INK,True,'c')
        text(s,733,yy+1,157,f"{r['l2']:.3f}" if j==0 else f"{r['l2']:.4f}",25,INK,True,'c')
    for i,x in enumerate((548,733)):
        eq(s,x,236,158,rf'\ell_{i+1}',20,TEAL,'c')
    line(s,542,397,907,397)
    text(s,545,411,361,'Each solution still admits two relative signs.',17,TEAL,True)
    notes(s,"""The first column is the common line. The second is the additional direction in the down plane. The lepton Gram matrix is the down Gram matrix multiplied on both sides by diag(ℓ₁,ℓ₂). Its determinant fixes the product, while its trace produces a quadratic in ℓ₁². Both roots are physical at these inputs.

In the notation of the manuscript, a_d = (yb² |Vus|² + ys² |Vub|²)/(1 − |Vud|²) and k_d = yb² + ys² − a_d. The lepton inputs are yμ and yτ. The first-family mass terms are neglected at this order.

ℓ₁ measures the relative projection of the primary direction. ℓ₂ includes the normalization of the second lepton direction induced by the new ten. That extra normalization matters in the determinant test.""",(EXT,DATA))


def projection():
    s=page('The projection','One missing direction fixes the coupling ratio',
           'CHIRAL-VACUUM  §15    /    Equation (28)    ·    Matrix derivation on slide 11',EXT,True)
    text(s,48,122,850,'One combination of the quark doublets pairs with a heavy field. This changes their overlap matrix by rank one.',18.5,'D4E1E9')
    label(s,48,201,383,'CHANGE IN THE GRAM MATRIX',AQUA)
    eq(s,47,251,408,r'G_{\rm before}-G_{\rm after}=r\,r^{T}',21,WHITE)
    arrow(s,449,251,504,251,GOLD,2.1,10)
    eq(s,535,251,370,r'\det(G_{\rm before}-G_{\rm after})=0',20.5,WHITE,'l')
    line(s,48,306,912,306,DEEP)
    eq(s,56,365,848,r'\big(2+\xi^2-\ell_2^{-2}\big)(1-R^2)=\big(1-\sigma\,|V_{ud}|\,R/\ell_2\big)^2',27,AQUA,'c')
    text(s,49,416,853,'ξ measures mixing with the new ten. The sign σ = ±1 specifies the relative orientation.\nTwo lepton solutions and two signs give four possible ratios R at each ξ.',16.8,WHITE,False,'c')
    notes(s,"""A Gram matrix records lengths and overlaps. The heavy field that removes a combination is called a flip in the paper. Once both light directions are expressed in the same kinetic metric, eliminating a single linear combination changes the Gram matrix by an outer product. The determinant of the change must vanish.

The components of the unknown removed direction have disappeared in equation (28). ξ measures the added ten’s mixing with the composite fields. The sign σ is the sign of a real overlap. Its magnitude is fixed by |Vud| because in the transverse two-plane both vectors and their normals subtend the same unsigned angle.

There is one positive solution for R for each ℓ₂ and sign. Slide 11 gives the explicit matrix and the positivity check. An additional independent projection would generally destroy this rank-one relation.""",(EXT,CODE))


def finite():
    s=page('From a bound to a benchmark','What fixes the size of the new mixing?',
           'CHIRAL-VACUUM  §15    /    Equations (28) and (29)    ·    The equal-strength benchmark',EXT)
    text(s,48,123,852,'The geometry bounds charm from above. Two extra assumptions give a narrow range.',18)
    label(s,48,185,385,'AT THE MATCHING SCALE')
    eq(s,48,230,404,r'y_{\times}=y_0,\qquad |\kappa_H\bar s|=|M_5|',20)
    text(s,48,270,391,'The crossed and original vertices have equal strength. The two up-Higgs projections have equal magnitude.',17.5)
    text(s,48,375,392,'χ is the weight of the primary quark state. At fixed χ the two curves meet once.',17.5,TEAL,True)
    # Exact curves for the third branch. Points and labels use the same calculation.
    x0,x1,y0,y1=518,890,407,195
    X=lambda x:x0+(x1-x0)*x/.13
    Y=lambda v:y0-(y0-y1)*v/.19
    left=lambda x:ct.invert(ct.BASE,True,-1,x)[3]/yt
    f=lambda x:left(x)/(math.sqrt(w*(1-w))*(1-left(x)**2))
    g=lambda x:x/math.sqrt((1+x*x)*.5)
    for val in (0,.05,.10,.15):
        line(s,x0,Y(val),x1,Y(val),RULE,.75)
        text(s,460,Y(val)-9,47,f'{val:.2f}',12.5,DIM,False,'r')
    line(s,x0,y1,x0,y0,DIM,1.1);line(s,x0,y0,x1,y0,DIM,1.1)
    for val in (0,.04,.08,.12):
        line(s,X(val),y0,X(val),y0+5,DIM)
        text(s,X(val)-22,y0+7,44,f'{val:.2f}',12.5,DIM,False,'c')
    curve(s,[(X(x),Y(f(x))) for x in np.linspace(0,.13,60)],TEAL,3.3)
    curve(s,[(X(x),Y(g(x))) for x in np.linspace(0,.13,60)],RUST,2.7)
    ax,ay=X(near['xi']),Y(f(near['xi']))
    line(s,ax,ay,ax,y0,DIM,1,True)
    dot(s,ax,ay,5.6,INK,WHITE,1.6)
    eq(s,x0,172,78,r"|C'/A_u|",16,INK)
    label(s,x0+73,164,x1-x0-73,'AT χ = ½',DIM)
    text(s,530,267,176,'Mass and CKM relation',13.5,TEAL,True)
    text(s,657,206,154,'Vectorlike mixing',14,RUST,True,'r')
    text(s,ax+12,ay+9,174,'ξ = 0.06780',16.5,INK,True)
    text(s,485,447,427,'Mixing ξ  ·  larger ℓ₁, negative sign',14.3,DIM,False,'c')
    notes(s,"""Equation (28) makes R increase with ξ². On the hierarchical solution, the predicted y = yc/yt decreases. The ξ → 0 limit sets an upper bound. At exactly zero mixing the mass matrix goes back to rank one, so this is a limiting value.

For the finite comparison we impose the two matching equalities shown. The plot is the pair of expressions for |C′/Au| in equation (29). The teal line decreases slightly, and the orange curve increases. This particular example takes the larger ℓ₁ root, σ = −1 and χ = 1/2. Their intersection fixes ξ without an input for yc.

χ is the common primary light weight in the two quark sectors. Taking the two limits of 0 < χ < 1 gives the central envelope. The equalities are model inputs. With an arbitrary common strength only the upper bound follows.""",(EXT,CODE))


def errorbar(s,X,mean,dev,y,c,kind='dot'):
    a,b=X(mean-dev),X(mean+dev)
    line(s,a,y,b,y,c,2.3)
    for x in (a,b):
        line(s,x,y-6,x,y+6,c,1.9)
    if kind=='dot':
        dot(s,X(mean),y,5.2,c,WHITE,1.2)
    else:
        polygon(s,[(X(mean)-6,y),(X(mean),y-6),(X(mean)+6,y),(X(mean),y+6)],c)


def branches():
    s=page('The comparison','One branch overlaps the measured charm range',
           'CROSSED_TEN.PY    /    Four alternatives at χ = ½    ·    Reference from Antusch, Hinze and Saad (2025)',CODE)
    text(s,48,120,866,'Charm was omitted from the calculation. The reference value was already known.',18)
    x0,x1,y0,y1=332,784,218,402
    X=lambda t:x0+(t-1.25)/(3.92-1.25)*(x1-x0)
    # Colour and marker labels intentionally carry redundant information.
    rect(s,44,309,873,47,PALE)
    rect(s,X(ref-dref),y0,X(ref+dref)-X(ref-dref),y1-y0,'F2D0B8')
    line(s,X(ref),y0,X(ref),y1,RUST,1.2)
    for val in (1.5,2.,2.5,3.,3.5):
        line(s,X(val),y0,X(val),y1,RULE,.7)
        text(s,X(val)-19,y1+4,38,f'{val:.1f}',13,DIM,False,'c')
    for xx,width,name in [(50,81,r'\ell_1'),(136,54,r'\sigma'),(202,109,'R')]:
        eq(s,xx,190,width,name,17,DIM,'c')
    eq(s,333,190,115,r'10^3\, y_c(M_Z)',16,INK)
    text(s,465,177,315,'Reference   3.56 ± 0.06',15.8,RUST,True,'r')
    label(s,781,183,137,'CALCULATED',DIM,'c')
    line(s,47,208,913,208,RULE,1)
    for i,r in enumerate(rows):
        yy=234+49*i
        c=TEAL if i==2 else BODY
        for xx,width,val in [(50,81,f"{r['l1']:.5f}"),(136,54,'−' if r['sign']==-1 else '+'),
                             (202,109,f"{r['ratio']:.5f}"),(783,132,f"{r['charm']:.3f}")]:
            text(s,xx,yy-13,width,val,17.4 if xx<780 else 19,c,i==2 or xx>=780,'c')
        errorbar(s,X,r['charm'],r['sigma'][2]*1000,yy,c)
    text(s,48,444,855,'Dots give the four central values. Whiskers propagate independent input shifts only.',15.2,DIM)
    notes(s,"""The horizontal axis is one thousand times the running charm Yukawa at MZ. The vertical band is the reference determination. Its central value and uncertainty come from equations (2.4)–(2.5) of Antusch, Hinze and Saad, using their 2024-input set. The plotted uncertainties on the calculated points are the quadrature sums of independent input shifts.

One relation has four discrete branches. Only the larger first multiplier combined with the negative sign reaches this band at the illustrated precision. We did not fit the relative strengths of B′ and C′. The physical mechanism has yet to select this branch.

This comparison is retrospective. The error bars omit theory uncertainty and are not confidence intervals. The source script reconstructs the projected directions, quark rotation and lepton spectrum on each branch.""",(CODE,DATA,ISSUE))


def precision():
    s=page('Precision','The overlap depends on input uncertainty',
           'CHIRAL-VACUUM  §15    /    Larger first multiplier and negative sign',EXT)
    text(s,48,124,865,'At χ = ½ the model gives R = 0.4023 ± 0.0047. The central charm value requires R = 0.3981.',18)
    xl,xr=331,879
    X=lambda t:xl+(t-3.35)/(3.70-3.35)*(xr-xl)
    eq(s,50,189,207,r'10^3\, y_c(M_Z)',19,INK)
    for v in (3.35,3.40,3.45,3.50,3.55,3.60,3.65,3.70):
        line(s,X(v),209,X(v),388,RULE,.7)
        text(s,X(v)-24,176,48,f'{v:.2f}',13.2,DIM,False,'c')
    for y,t,subt,c in [(230,'Reference','3.560 ± 0.060',RUST),
                       (295,'Calculated at χ = ½','3.523 ± 0.108',TEAL),
                       (360,'Mixing alone','3.5097 to 3.5359',INK)]:
        text(s,49,y-22,262,t,17,c,True)
        text(s,49,y,262,subt,16,DIM)
    errorbar(s,X,ref,dref,230,RUST,'diamond')
    line(s,X(ref),236,X(ref),387,RUST,.95,True)
    errorbar(s,X,near['charm'],near['sigma'][2]*1000,295,TEAL)
    line(s,X(near['low']),360,X(near['high']),360,INK,7)
    for val in (near['low'],near['high']):
        dot(s,X(val),360,4.2,PAPER,INK,1.7)
    text(s,48,418,858,'No choice of χ reaches 3.56 at central inputs. An exact match would require ξ² = −0.00825.',17.3,INK,True)
    text(s,48,450,856,'The mixing range is a model variation. The two error bars reflect separate input uncertainties.',14.8,DIM)
    notes(s,"""The reference point is 3.56 with quoted input error 0.06. The benchmark gives 3.5227 with input sensitivity 0.1078. Their separation is about 0.30 combined input errors, using independent shifts for illustration. There is no controlled error for finite thresholds at the measured couplings.

The short dark segment sweeps the primary weight at fixed central data, with the extra matching equalities. Its endpoints are limits. They are distinct from the measurement and propagation bars.

For the same branch, the required central ratio is R = 0.39814, compared with 0.40228 with input sensitivity about 0.0047. Solving the determinant relation at the exact central target gives a negative ξ², impossible for a real mixing strength. These are two readings of the same comparison, so counting them as two successes would double count the data.""",(EXT,CODE,DATA))


def vacuum():
    s=page('Local stability','One Higgs direction can turn unstable on its own',
           'CHIRAL-VACUUM  §15    /    Stability of the branch    ·    Leading weak-limit example',EXT)
    text(s,48,120,866,'The extra Higgs doublet lowers one squared mass. Tuning it through zero allows a weak vacuum.',17.5)
    x0,x1,y0,y1=99,491,405,201
    X=lambda x:x0+(x-1.1)/(2.9-1.1)*(x1-x0)
    Y=lambda v:y0-(v+.37)/(1.39)*(y0-y1)
    label(s,48,167,441,'HIGGS SQUARED MASSES IN UNITS OF Δ')
    rect(s,x0,Y(0),X(2)-x0,y0-Y(0),'F9E6D7')
    for k in (-.3,0,.3,.6,.9):
        line(s,x0,Y(k),x1,Y(k),DIM if k==0 else RULE,1.1 if k==0 else .7)
        text(s,47,Y(k)-8,41,f'{k:.1f}'.replace('-','−'),12.3,DIM,False,'r')
    for k in (1.2,1.6,2.,2.4,2.8):
        text(s,X(k)-21,y0+1,42,f'{k:.1f}',12.8,DIM,False,'c')
    line(s,x0,y1,x0,y0,DIM,1)
    line(s,X(2),y1,X(2),y0,DIM,1,True)
    for delta,col in [(0,INK),(-2,TEAL)]:
        line(s,x0,Y((1.1+delta)/3),x1,Y((2.9+delta)/3),col,2.8)
        dot(s,X(2),Y((2+delta)/3),4.8,col,WHITE,1)
    text(s,129,220,192,'Orthogonal doublet',14,INK,True)
    text(s,158,314,115,'Light doublet',14,TEAL,True)
    eq(s,x0,452,x1-x0,r'x=|m_+|^2/\Delta',16,DIM,'c')
    label(s,548,167,361,'EQUAL HIGGS WEIGHTS')
    eq(s,548,216,361,r'm_{\rm light}^2/\Delta\simeq (x-2)/3',19)
    eq(s,548,257,361,r'm_{\perp}^2/\Delta\simeq x/3',19)
    text(s,548,302,367,'Just below x = 2, the positive quartic stabilizes the light direction. The smallest matter curvature stays near 0.106 Δ.',17)
    text(s,548,408,367,'This is a local result in the ordered weak limit. Stability at measured couplings remains open.',15.5,TEAL,True)
    notes(s,"""Here Δ is the positive soft mass-squared scale. This leading example takes the three up-Higgs weights to be 1/3, with χ = 1/2 and χE ≈ 0.1854. The horizontal axis is the tunable Higgs mass parameter in units of Δ. The graph shows the curvature at the symmetric origin, before rolling to the new minimum.

At x = 2 the light eigenvalue crosses zero with positive derivative 1/3. The other doublet retains 2Δ/3. A small negative displacement and a positive electroweak quartic give the broken minimum in the weak limit. The smallest primary matter curvature is (4/7)χE Δ. The new heavy rows have positive supersymmetric gaps and parametrically smaller shifts.

This argument assumes the sequestered soft sector of the paper. It does not establish a global minimum, a lifetime or stability after threshold matching at observed couplings.""",(EXT,MANUSCRIPT+'#7-electroweak-breaking-on-the-positive-scalar-branch'))


def close():
    s=page('Discussion','A second test would measure the pole weights',
           'DUALSM  #47    /    Calculation and discussion on GitHub',ISSUE,True)
    text(s,48,125,846,'The compatible branch requires a particular ratio of lepton and quark projections.',18.5,'D4E1E9')
    label(s,48,201,400,'REQUIRED ON THE NEAR BRANCH',AQUA)
    eq(s,45,282,398,r'\frac{\chi_E}{\chi}=\ell_1^2\simeq 0.3708',34,WHITE)
    text(s,48,353,384,'These weights measure the primary component of the lepton and quark states. The other lepton solution requires a ratio of just 0.00228.',17,'D9E5EB')
    line(s,474,192,474,449,DEEP)
    for y,h,body in [
        (193,'Which sign does the vacuum select?', 'The algebra keeps both signs. The compatible branch needs the negative one.'),
        (291,'What sets the lepton projection?', 'The extension allows an independent lepton coupling. Its origin is still unknown.'),
        (389,'How large are threshold corrections?', 'The comparison needs a theory error at physical couplings.')]:
        text(s,510,y,402,h,18,AQUA,True)
        text(s,510,y+30,397,body,15.7,'D4E1E9')
    notes(s,"""The required projection ratio is ℓ₁², about 0.3708 for the larger first multiplier. The other lepton root would imply about 0.00228. The weights are model quantities, so a separate current or pole-residue measurement with fixed normalization is needed. The ratio alone would distinguish the lepton roots but would not determine the sign.

The main achievement of issue 47 is a conditional, reproducible charm test and a stable example in the weak limit. The model still needs a mechanism selecting the relative lepton coupling and sign. Another task is to propagate finite thresholds through the inverse, particularly because the residual flip component is only about 0.047.

For discussion, which of these quantities can a companion calculation determine without referring back to the charm measurement?""",(ISSUE,EXT,CODE))


def derivation():
    s=page('Backup   /   1 of 3','Why the determinant vanishes',
           'CHIRAL-VACUUM  §15    /    Projection in the canonically normalized metric',EXT)
    text(s,48,115,859,'Use the two directions e = 12 and a = (12 + 21)/√2. The heavy row removes the direction x̂.',17.5)
    eq(s,47,174,861,r'P=I-\hat{x}\hat{x}^{T},\qquad G=P-\frac{\xi^2(Pa)(Pa)^T}{1+\xi^2 a^TPa},\qquad g_0=(1+\xi^2)^{-1}',18,INK,'c')
    eq(s,48,240,861,r'\ell_2^2=\frac{g_0}{2e^TGe},\qquad R^2=\frac{a^TGa}{g_0},\qquad\sigma|V_{ud}|=\frac{e^TGa}{\sqrt{(e^TGe)(a^TGa)}}',18,INK,'c')
    text(s,48,286,855,'In the basis (√2 e, a), removing one direction subtracts an outer product.',17.5,INK,True)
    eq(s,49,361,860,r'\frac{G_{\rm before}-G_{\rm after}}{g_0}=\begin{pmatrix}2+\xi^2-\ell_2^{-2}&1-\sigma |V_{ud}|R/\ell_2\\1-\sigma |V_{ud}|R/\ell_2&1-R^2\end{pmatrix}',22,TEAL,'c')
    text(s,48,418,852,'Setting this determinant to zero gives equation (28). Reversing the normalization recovers a real direction to remove on each of the four branches.',16.5)
    notes(s,"""Here a is the symmetric direction called u′ₛ in the paper. The species tensors 12 and 21 are orthonormal. Before the heavy row is removed, the metric is G₀ = (I + ξ² aaᵀ)⁻¹. Removing a linear combination subtracts G₀ x̂ x̂ᵀ G₀/(x̂ᵀG₀x̂). This is a rank-one Schur complement. Compress both matrices to the two displayed directions.

Define A = eᵀGe, B = eᵀGa, D = aᵀGa. Then ℓ₂² = g₀/(2A), R² = D/g₀ and B = σ |Vud|√(AD). Substitution into the scaled two-by-two matrix gives the displayed difference. Taking the determinant yields the central restriction.

For sufficiency, undo the ten mixing on the measured two-dimensional compression. Its two eigenvalues must be 1 and a number between zero and one. The script checks this, reconstructs the flip and recovers the CKM matrix including its phase.""",(EXT,CODE))


def higgs():
    s=page('Backup   /   2 of 3','How the Higgs projection fixes the mixing',
           'CHIRAL-VACUUM  §15    /    Mass rows, anomaly budget and equation (29)',EXT)
    label(s,48,125,863,'HIGGS MASS MATRIX AND LIGHT DIRECTION AT ZERO m₊')
    eq(s,51,202,854,r'{\cal M}_H=\begin{pmatrix}0&tk_H&\kappa_H\bar s\\m_+&t^\prime c_H&0\\0&0&M_5\end{pmatrix},\qquad u\ \propto\ \left(1,-\frac{tk_H}{t^\prime c_H},-\frac{\kappa_H\bar s}{M_5}\right)^T',21,INK,'c')
    text(s,48,271,852,'Completing the Higgs doublets into a vectorlike five pair cancels the mixed hypercharge trace. Together with the ten pair, the visible matter indices increase by (4, 4, 4).',16.5)
    line(s,48,337,912,337,RULE)
    label(s,48,355,860,'EQUAL-STRENGTH BENCHMARK')
    eq(s,49,411,861,r"\left|\frac{C'}{A_u}\right|=\frac{y}{\sqrt{w(1-w)}\,(1-y^2)}=\frac{\xi}{\sqrt{1+\xi^2}\sqrt{1-\chi}}",22.2,TEAL,'c')
    text(s,48,456,858,'Here w = sin²θ. The last equality uses the two matching assumptions on slide 6.',14.9,DIM)
    notes(s,"""At m₊ = 0 the displayed vector annihilates the mass matrix from the left. The light mass at small m₊ is |u₂ m₊| to leading order, with u normalized. Choose tkH = t′cH and |κH s̄| = |M₅| for the equal weights on slide 9.

The other heavy fields form a vectorlike ten and its conjugate. The incomplete doublet pair would give a nonzero hypercharge–X trace. The triplet partners cancel it above their thresholds and have only vectorlike masses here. These choices do not establish unified gauge dynamics.

For the last equation, use |AᵤB′| = yt²√(w(1−w))(1−y²) and |B′C′| = yc yt. Divide. The mixing formula on the right follows only after fixing the ratio of the two vertex strengths times the Higgs projection ratio.""",(EXT,))


def errors():
    s=page('Backup   /   3 of 3','Which inputs drive the uncertainty?',
           'ANTUSCH, HINZE & SAAD    /    arXiv:2510.01312, eqs. (2.4)–(2.5)    ·    Click for the input table',DATA)
    text(s,48,118,855,'The CKM angle θ₂₃ and phase δ account for about 83% of the propagated variance on the near branch.',17.7)
    label(s,48,179,417,'ABSOLUTE SHIFT IN THE SCALED CHARM YUKAWA')
    contributions=abs(near['shifts'])
    for i,(name,idx) in enumerate([('sin θ₂₃',2),('CKM phase δ',3),('Strange Yukawa',4),('Top Yukawa',8),('Other five',None)]):
        val=contributions[idx] if idx is not None else np.linalg.norm(contributions[[0,1,5,6,7]])
        y=221+39*i
        text(s,48,y-12,137,name,15.8,INK)
        rect(s,190,y-5,215,10,'E3E9E6')
        rect(s,190,y-5,215*val/.075,10,TEAL if i<2 else '759696')
        text(s,412,y-11,64,f'{val:.4f}',15.5,INK,True,'r')
    text(s,48,418,425,'Each input is shifted up and down by its quoted error. The last bar combines five shifts in quadrature.',14.8,DIM)
    line(s,499,172,499,460,RULE)
    label(s,525,166,382,'RUNNING INPUTS AT THE Z SCALE')
    params=[]
    symbols=[r's_{12}',r's_{13}',r's_{23}',r'\delta',r'10^3 y_s',r'10^3 y_b',
             r'10^3 y_\mu',r'10^3 y_\tau',r'y_t']
    for i,(name,decimals) in enumerate(zip(symbols,[4,5,5,3,3,2,6,4,3])):
        scale=1000 if 4<=i<8 else 1
        val,err=ct.BASE[i]*scale,ct.ERR[i]*scale
        params.append(rf'{name}&={val:.{decimals}f}\pm{err:.{decimals}f}')
    params[3]+=r'\ {\rm rad}'
    for center,values in [(252,params[4:]),(370,params[:4])]:
        eq(s,525,center,386,r'\begin{aligned}'+r'\\'.join(values)+r'\end{aligned}',14.5,INK)
    text(s,525,434,384,'Reproduce with scripts/crossed_ten.py',15.8,TEAL,True,link=CODE)
    notes(s,"""Use the 2024-input column of the running Standard Model parameters in the MS-bar scheme at MZ. sᵢⱼ means sin θᵢⱼ. The fourth CKM input is the phase in radians. All displayed quantities come from equations (2.4) and (2.5) of Antusch, Hinze and Saad.

For each of the nine independent inputs the script takes half the difference between the two shifted charm outputs at fixed χ = 1/2. The sum of the squares gives the illustrative input variance. The largest contributions are 0.07045 from sin θ₂₃ and 0.06834 from the CKM phase, in units of 10³ yc. Quark and lepton correlations could change the result. The nine varied inputs exclude the comparison value yc, whose separate error is 0.06 in the same units.

The source code and full paper are linked below.""",(DATA,CODE,EXT,ISSUE))


def build(pptx_only=False):
    global scratch
    with tempfile.TemporaryDirectory() as d:
        scratch=Path(d)
        for slide in [cover,texture,geometry,lepton,projection,finite,branches,
                      precision,vacuum,close,derivation,higgs,errors]:
            slide()
        assert len(prs.slides)==13
        # LibreOffice otherwise applies the theme shadow to thin grid lines.
        for slide in prs.slides:
            for shape in slide.shapes:
                effect=shape._element.find(qn('p:style')+'/'+qn('a:effectRef'))
                if effect is not None:
                    effect.set('idx','0')
        prs.save(HERE/'charm-47.pptx')
        if pptx_only:
            return
        sp.run(['libreoffice','-env:UserInstallation='+ (scratch/'profile').as_uri(),
                '--headless','--convert-to','pdf','--outdir',d,str(HERE/'charm-47.pptx')],
               env={**os.environ,'XDG_RUNTIME_DIR':d,'HOME':d},check=True)
        pdf=scratch/'charm-47.pdf'
        assert pdf.stat().st_size>10000
        (HERE/'charm-47.pdf').write_bytes(pdf.read_bytes())


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pptx-only',action='store_true',help='Skip LibreOffice PDF export')
    build(parser.parse_args().pptx_only)
