"""Render eight paper-size views of the verified beta x gamma experiment.

Requires reportlab, pypdf, Poppler (pdftoppm and pdftocairo), and the listed
Windows fonts. Run from any directory. No models or network access are used.
"""
from __future__ import annotations

import csv
import io
import os
import subprocess
from pathlib import Path
from statistics import fmean
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED

from pypdf import PdfReader, PdfWriter
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

OUT = Path(__file__).resolve().parent
DATA = OUT.parent
FONTROOT = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
for key, filename in {
    "T": "times.ttf", "TB": "timesbd.ttf", "TI": "timesi.ttf",
    "S": "arial.ttf", "SB": "arialbd.ttf", "C": "calibri.ttf", "CB": "calibrib.ttf",
    "ZH": "msyh.ttc", "ZB": "msyhbd.ttc",
}.items():
    fm.registerFont(TTFont(key, str(FONTROOT / filename)))

B = (0.125, 0.25, 0.50)
G = (0.025, 0.05, 0.10)
BT = ("0.125", "0.25", "0.50")
GT = ("0.025", "0.05", "0.10")
MEASURES = ("source", "transfer")
TITLES = ("(a) In-domain Macro-F1 (%)", "(b) Transfer Macro-F1 (%)")
SCALES = ((77, 78, 79, 80, 81), (60, 63, 66, 69, 72))
INK, LABEL = "#142135", "#26354a"
WIDTH = 504


def rows(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def read_experiment():
    records, grid = rows("by_case.csv"), rows("grid.csv")
    assert len(records) == 180 and len(grid) == 9
    values = {}
    for row in grid:
        b, g = float(row["beta"]), float(row["gamma"])
        for i, kind in enumerate(MEASURES):
            matches = [r for r in records if r["domain"] == kind and
                       (float(r["beta"]), float(r["gamma"])) == (b, g)]
            assert len(matches) == len({r["case"] for r in matches}) == 10
            assert all(r["status"] == "completed" for r in matches)
            val = float(row[f"{kind}_lr_pct"])
            assert abs(fmean(float(r["lr_f1_pct"]) for r in matches) - val) < 1e-9
            assert SCALES[i][0] <= val <= SCALES[i][-1]
            values[i, G.index(g), B.index(b)] = val
    assert len(values) == 18
    return values


DATASET = read_experiment()


def tile_value(panel, row, col, delta=False):
    val = DATASET[panel, row, col]
    if delta:
        val -= DATASET[panel, 1, 1]
    return val


def text_value(v, delta=False):
    if delta and v:
        return f"{v:+.2f}".replace("-", "−")
    return f"{v:.2f}"


def rgb(hexcode):
    return tuple(int(hexcode[i:i+2], 16) for i in (1, 3, 5))


def color_at(stops, t):
    scaled = max(0, min(t, 1)) * (len(stops)-1)
    lo = min(int(scaled), len(stops)-2)
    return "#" + "".join(f"{round(x+(scaled-lo)*(y-x)):02x}"
                         for x, y in zip(rgb(stops[lo]), rgb(stops[lo+1])))


def lettering(fill):
    def light(x):
        x = x / 255.
        return x/12.92 if x <= 0.04045 else ((x+.055)/1.055)**2.4
    lum = sum(w*light(v) for w, v in zip((.2126,.7152,.0722), rgb(fill)))
    if lum < .179:
        return "#ffffff"
    return "#000000" if lum < .21 else "#071625"


BLUE = ("#f3f8fe","#d2e5f5","#9cc9e3","#5a9ecf","#125c9d","#062e63")
LAGOON = ("#ffffd9","#e0f3b0","#8dd2bd","#38b4c0","#2182b8","#24499b","#0b205f")
EMBER = ("#1a112d","#501a54","#942961","#d13857","#f37150","#fdaf83","#fff0d9")
REDGREEN = ("#922540","#df653f","#fcb86d","#fff2bb","#b7e19c","#41ae73","#005338")
TEAL = ("#e7f5f2","#b8e3d9","#70c4b6","#167b71","#08685f","#06463e")
COPPER = ("#fff1dd","#fed6ae","#f4a56a","#dd6c3e","#b54223","#772620")
INDIGO = ("#ecebfa","#ccc7f1","#b0a5eb","#6553aa","#503d94","#30225f")
MARINE = ("#e1f5f5","#aedee5","#67bbcb","#3497af","#105d7e","#073858")
DIFF = ("#8c2a13","#c95425","#f09b58","#fcd6a5","#faf9f4",
        "#bcdce7","#65b5cd","#237aab","#11406e")


def paint(value, panel, colors):
    if colors is DIFF:
        # Symmetric colour response, displayed only over the occupied region.
        return color_at(colors, .5 + value / 22.)
    lo, hi = SCALES[panel][0], SCALES[panel][-1]
    return color_at(colors, (value-lo)/(hi-lo))


def text(c, x, y, label, fs=10, face="T", ink=INK, where="middle"):
    # Centre on the body of a figure or capital. Greek descenders sit below it.
    c.setFillColor(HexColor(ink))
    c.setFont(face, fs)
    fn = {"middle":c.drawCentredString, "end":c.drawRightString, "start":c.drawString}[where]
    fn(x, y-.338*fs, str(label))


def line(c, x, y, x2, y2, color=LABEL, lw=.5):
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(lw)
    c.line(x,y,x2,y2)


def shape(c, x, y, w, h, fill=None, edge=None, lw=1, radius=0):
    if fill:
        c.setFillColor(HexColor(fill))
    if edge:
        c.setStrokeColor(HexColor(edge))
        c.setLineWidth(lw)
    if radius == "disk":
        c.circle(x+w/2, y+h/2, min(w,h)/2, stroke=bool(edge), fill=bool(fill))
    elif radius:
        c.roundRect(x,y,w,h,radius,stroke=bool(edge),fill=bool(fill))
    else:
        c.rect(x,y,w,h,stroke=bool(edge),fill=bool(fill))


def frame(c, x, y, w, h, radius=0, extra=0):
    size = 1.22
    for col, lw in (("#ffffff",size+1.9),("#10151e",size)):
        shape(c, x-extra,y-extra,w+2*extra,h+2*extra,edge=col,lw=lw,radius=radius)


def poly(c, points, fill):
    p = c.beginPath()
    p.moveTo(*points[0])
    for pt in points[1:]:
        p.lineTo(*pt)
    p.close()
    c.setFillColor(HexColor(fill))
    c.drawPath(p, stroke=0, fill=1)


def colorbar(c, x, y, length, colors, panel, vertical=True, face="T", fs=9.2, width=6):
    ticks = SCALES[panel] if colors is not DIFF else (-11,-9,-7,-5,-3,-1,0,1)
    lo, hi = ticks[0], ticks[-1]
    if colors is DIFF:
        stops = [paint(t, panel, colors) for t in (lo,-8.25,-5.5,-2.75,0,1)]
        offsets = [(u-lo)/(hi-lo) for u in (lo,-8.25,-5.5,-2.75,0,1)]
    else:
        stops = colors
        offsets = [j/(len(stops)-1) for j in range(len(stops))]
    c.saveState()
    path = c.beginPath()
    path.rect(x,y,width if vertical else length,length if vertical else width)
    c.clipPath(path, stroke=0, fill=0)
    c.linearGradient(x,y,x if vertical else x+length,y+length if vertical else y,
                     [HexColor(z) for z in stops], positions=offsets)
    c.restoreState()
    for t in ticks:
        at = length*(t-lo)/(hi-lo)
        s = str(t) if colors is not DIFF else (f"{t:+d}" if t else "0").replace("-","−")
        if vertical:
            line(c,x+width,y+at,x+width+2.1,y+at)
            text(c,x+width+4.1,y+at,s,fs,face,LABEL,"start")
        else:
            line(c,x+at,y,x+at,y-2.1)
            text(c,x+at,y-9.1,s,fs,face,LABEL)


def grid(c, panel, x, y, w, h, colors, face="T", fs=12, gap=0, radius=0,
         dividers=0, delta=False, emphasize=True):
    cw, ch = w/3, h/3
    best = max(tile_value(panel,r,j,delta) for r in range(3) for j in range(3))
    for r in range(3):
        for j in range(3):
            val = tile_value(panel,r,j,delta)
            bg = paint(val,panel,colors)
            left, bottom = x+cw*j, y+ch*(2-r)
            shape(c,left+gap/2,bottom+gap/2,cw-gap,ch-gap,fill=bg,radius=radius)
            font = face + "B" if val==best and emphasize else face
            color = "#115b80" if delta and val>0 else lettering(bg)
            text(c,left+cw/2,bottom+ch/2,text_value(val,delta),fs,font,color)
    if dividers:
        for k in (1,2):
            line(c,x+cw*k,y,x+cw*k,y+h,"#ffffff",dividers)
            line(c,x,y+ch*k,x+w,y+ch*k,"#ffffff",dividers)
    frame(c,x+cw+gap/2,y+ch+gap/2,cw-gap,ch-gap,radius,
          1.35 if gap else (-1.15 if not dividers else 0))


def axes(c, x, y, w, h, face="T", fs=10.7, top=False, align="center", gamma=True):
    ty = y+h+11 if top else y-11
    for j in range(3):
        text(c,x+(j+.5)*w/3,ty,BT[j],fs,face,LABEL)
        if gamma:
            text(c,x-6,y+(2.5-j)*h/3,GT[j],fs,face,LABEL,"end")
    if gamma:
        text(c,x-40,y+h/2+1,"γ",14.6,"TI")
    if align=="end":
        text(c,x+w+9,ty+1,"β",14.3,"TI")
    else:
        text(c,x+w/2,ty+(16 if top else -15),"β",14.1,"TI")


def classic_panel(c,i,x):
    grid(c,i,x,34,159,159,BLUE,fs=12.7,dividers=1.15)
    axes(c,x,34,159,159)
    colorbar(c,x+7+159,34,159,BLUE,i)
    text(c,x+79.5,209,TITLES[i],12.4,"TB")


def classic(c):
    for i in (0,1):
        classic_panel(c,i,55+i*251)


def one_column():
    mem,c = canvas(243,452,"ResCo-LF | one-column layout")
    for i in (0,1):
        c.saveState()
        c.translate(0,230*(1-i))
        classic_panel(c,i,50)
        c.restoreState()
    c.showPage()
    c.save()
    return mem.getvalue()


def golden(c):
    for i in (0,1):
        x = 55 + i*251
        grid(c,i,x,53,159,159,LAGOON,face="T",fs=12.2)
        axes(c,x,53,159,159,fs=10.5)
        colorbar(c,x+166,53,159,LAGOON,i,width=7)
        text(c,x+79.5,8,TITLES[i],11.6,"T")


def ember(c):
    for i in (0,1):
        x = 49+i*251
        grid(c,i,x,53,172,116,EMBER,face="T",fs=12.1)
        axes(c,x,53,172,116,fs=10.2)
        colorbar(c,x+178,53,116,EMBER,i,width=5.5)
        text(c,x+86,8,TITLES[i],11.8,"TB")


def two_tone(c):
    for i in (0,1):
        x = 51+i*251
        grid(c,i,x,53,166,145,REDGREEN,face="S",fs=11.1)
        axes(c,x,53,166,145,face="S",fs=9.6)
        colorbar(c,x+172,53,145,REDGREEN,i,face="S",fs=8.4)
        text(c,x+83,8,TITLES[i],12.1,"TB")


def rounded(c):
    for i, ramp in enumerate((TEAL,COPPER)):
        x = 52+i*235
        grid(c,i,x,28,197,111,ramp,face="C",fs=13.1,gap=4.8,radius=5.2)
        axes(c,x,28,197,111,face="C",fs=11,top=True,align="end",gamma=i==0)
        colorbar(c,x+3,17,191,ramp,i,False,face="C",fs=9.5,width=4.4)
        text(c,x+98.5,171,TITLES[i],13,"CB")


def circles(c):
    for i, ramp in enumerate((INDIGO,MARINE)):
        x=56+250*i
        grid(c,i,x,33,162,162,ramp,face="S",fs=10.45,gap=6.6,radius="disk")
        axes(c,x,33,162,162,face="S",fs=9.5)
        colorbar(c,x+168,36.5,155,ramp,i,face="S",fs=8.3,width=5)
        text(c,x+81,209,TITLES[i],11.5,"SB")


def split(c):
    x, y, cw, ch = 56, 35, 85, 54
    for row in range(3):
        for col in range(3):
            a,b = x+col*cw,y+(2-row)*ch
            for i, ramp in enumerate((BLUE,COPPER)):
                v = tile_value(i,row,col)
                fill = paint(v,i,ramp)
                corner = (a,b+ch) if i==0 else (a+cw,b)
                poly(c,[(a,b),corner,(a+cw,b+ch)],fill)
                best = v == max(tile_value(i,r,j) for r in range(3) for j in range(3))
                text(c,a+cw*(.293 if i==0 else .707),b+ch*(.71 if i==0 else .29),
                     text_value(v),11.5,"TB" if best else "T",lettering(fill))
            line(c,a,b,a+cw,b+ch,"#ffffff",.95)
    for k in (1,2):
        line(c,x+k*cw,y,x+k*cw,y+3*ch,"#ffffff",1.85)
        line(c,x,y+k*ch,x+3*cw,y+k*ch,"#ffffff",1.85)
    frame(c,x+cw,y+ch,cw,ch)
    axes(c,x,y,3*cw,3*ch)
    for i,ramp in enumerate((BLUE,COPPER)):
        a, b=341, 159-81*i
        poly(c,[(a,b-7),(a+15,b+7),(a+15,b-7) if i else (a,b+7)],ramp[-2])
        text(c,a+21,b,("In-domain","Transfer")[i],12.5,"TB",INK,"start")
        text(c,a,b-17,"Macro-F1 (%)",10.2,"T",LABEL,"start")
        colorbar(c,a,b-33,135,ramp,i,False,"T",9,6)


def differences(c):
    for i in (0,1):
        x=55+232*i
        grid(c,i,x,60,191,114,DIFF,face="S",fs=10.9,dividers=1.25,delta=True,emphasize=False)
        axes(c,x,60,191,114,face="S",fs=9.6,align="end",gamma=i==0)
        text(c,x+95.5,189,("(a) In-domain Δ Macro-F1","(b) Transfer Δ Macro-F1")[i],11.5,"SB")
    colorbar(c,131,17,242,DIFF,0,False,"S",8.5,5.8)
    text(c,252,32.2,"Change from default (percentage points)",9.4,"S",LABEL)


STYLES = [
    ("A_blue", "单色方格", "同色系 · 独立色标", 222, classic),
    ("B_lagoon", "黄绿蓝方格", "连续色块 · 下置图题", 220, golden),
    ("C_ember", "紫红至浅桃", "亮色高分 · 扁矩形", 177, ember),
    ("D_spectrum", "红黄绿矩阵", "冷暖对照 · 格内注数", 206, two_tone),
    ("E_tiles", "青橙圆角格", "共享纵轴 · 水平色条", 184, rounded),
    ("F_circles", "等径圆点", "面积固定 · 颜色编码", 222, circles),
    ("G_split", "对角双值格", "左上域内 · 右下迁移", 205, split),
    ("H_change", "相对默认值的变化", "共用色标 · 单位为百分点", 202, differences),
]


def canvas(w,h,title):
    mem=io.BytesIO()
    c=Canvas(mem,pagesize=(w,h),invariant=1,initialFontName="T",initialFontSize=10)
    c.setAuthor("ResCo-LF")
    c.setTitle(title)
    shape(c,0,0,w,h,fill="#ffffff")
    return mem,c


def single(st):
    key, name, _, ht, plot = st
    mem,c = canvas(WIDTH,ht,"ResCo-LF | "+key)
    plot(c)
    c.showPage()
    c.save()
    return mem.getvalue()


def overview():
    # A comparison sheet only. Publication figures contain no style identifiers.
    w,h=1124,1190
    mem,c=canvas(w,h,"ResCo-LF | beta and gamma | chart comparison")
    text(c,32,h-34,"β × γ",24,"TI",INK,"start")
    text(c,103,h-34,"超参数敏感性",19,"ZB",INK,"start")
    text(c,w-32,h-33,"ResCo-LF    /    10 个数据集    ·    10 个迁移方向",12,"ZH",LABEL,"end")
    text(c,32,h-65,"黑框标记默认配置（β = 0.25，γ = 0.05）    ·    A–G 为平均 Macro-F1（%），粗体为各指标最高分    ·    H 为相对默认值的变化（百分点）",12,"ZH",LABEL,"start")
    for j,(key,name,desc,ht,plot) in enumerate(STYLES):
        a=31+(j%2)*550
        b=h-88-(j//2)*271
        line(c,a,b,a+512,b,"#cbd3df",.85)
        text(c,a+1,b-19,key[0],14.5,"SB","#244a76","start")
        text(c,a+23,b-19,name,12.5,"ZB",INK,"start")
        text(c,a+510,b-19,desc,10.5,"ZH","#435774","end")
        c.saveState()
        c.translate(a+4,b-149-ht/2)
        plot(c)
        c.restoreState()
    c.showPage()
    c.save()
    return mem.getvalue()


def render(path, dest, dpi):
    subprocess.run(["pdftoppm","-singlefile","-r",str(dpi),"-png",str(path),str(dest)],
                   check=True, capture_output=True)


def main():
    (OUT/"png").mkdir(exist_ok=True)
    (OUT/"svg").mkdir(exist_ok=True)
    book=PdfWriter()
    book.add_metadata({"/Title":"ResCo-LF | beta and gamma | eight alternatives"})
    with TemporaryDirectory(dir=OUT,prefix="render_") as tmp, ZipFile(
            OUT/"heatmaps.zip","w",compression=ZIP_DEFLATED) as package:
        root=Path(tmp)
        for i,st in enumerate(STYLES):
            key=st[0]
            src=root/(key+".pdf")
            src.write_bytes(single(st))
            p=PdfReader(src).pages[0]
            pdftext=p.extract_text()
            for k in (0,1):
                for r in range(3):
                    for j in range(3):
                        signed = key=="H_change"
                        label=text_value(tile_value(k,r,j,signed),signed)
                        assert label in pdftext, (key, label)
            book.add_page(p)
            book.add_outline_item(key.replace("_","  "),i)
            render(src,OUT/"png"/key,600)
            svg=OUT/"svg"/(key+".svg")
            subprocess.run(["pdftocairo","-svg",str(src),str(svg)], check=True, capture_output=True)
            assert "<image " not in svg.read_text(encoding="utf-8")
            package.write(src,"pdf/"+src.name)
            package.write(OUT/"png"/(key+".png"),"png/"+key+".png")
            package.write(svg,"svg/"+svg.name)
            print(key, "OK", flush=True)
        with (OUT/"heatmaps.pdf").open("wb") as stream:
            book.write(stream)
        # Keep a second arrangement of style A for a single conference column.
        compact=root/"A_one_column.pdf"
        compact.write_bytes(one_column())
        render(compact,OUT/"png"/compact.stem,600)
        compact_svg=OUT/"svg"/"A_one_column.svg"
        subprocess.run(["pdftocairo","-svg",str(compact),str(compact_svg)],check=True)
        package.write(compact,"pdf/"+compact.name)
        package.write(OUT/"png"/"A_one_column.png","png/A_one_column.png")
        package.write(compact_svg,"svg/"+compact_svg.name)
        page=root/"overview.pdf"
        page.write_bytes(overview())
        render(page,OUT/"overview",134)
        package.write(OUT/"overview.png","overview.png")
        package.write(OUT/"heatmaps.pdf","heatmaps.pdf")
        package.write(DATA/"grid.csv","grid.csv")
        if (OUT/"README.md").exists():
            package.write(OUT/"README.md","README.md")


if __name__=="__main__":
    main()
