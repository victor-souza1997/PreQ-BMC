"""The same shapes form the PowerPoint, diagrams.net and standalone SVG views."""
from pathlib import Path
from xml.etree import ElementTree as ET

import ladc_lib as L

BLUE, GREEN = L.INDIGO, L.GREEN
TINT, PALE = "EDF2F8", "E6F2E9"


class Diagram:
    def __init__(self, slide, name, top, height):
        self.slide, self.name, self.top, self.height = slide, name, top, height
        self.cells = []
        self.colors = (BLUE, GREEN)

    def box(self, x, y, w, h, label, fill=TINT, ink=BLUE, size=15):
        self.cells.append(("box", x, y, w, h, label, fill, ink, size))
        L.shape(self.slide, x+.55, y+self.top, w, h, fill, ink, .9, kind="rect",
                paras=label.splitlines(), size=size, color=ink, bold=True)

    def edge(self, x, y, xx, yy):
        self.cells.append(("edge", x, y, xx, yy))
        L.arrow(self.slide, x+.55, y+self.top, xx+.55, yy+self.top, BLUE, 1.5)

    def save(self, dest):
        dest.mkdir(exist_ok=True, parents=True)
        width, height = 890, round(self.height*100)
        mx = ET.Element("mxfile", host="app.diagrams.net")
        page = ET.SubElement(mx, "diagram", name=self.name, id=self.name)
        graph = ET.SubElement(page, "mxGraphModel", pageWidth=str(width), pageHeight=str(height))
        root = ET.SubElement(graph, "root")
        ET.SubElement(root, "mxCell", id="0")
        ET.SubElement(root, "mxCell", id="1", parent="0")
        svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", viewBox=f"-3 -3 {width+6} {height+6}")
        defs = ET.SubElement(svg, "defs")
        marker = ET.SubElement(defs, "marker", id="tip", viewBox="0 0 10 10", refX="9", refY="5", markerWidth="5", markerHeight="5", orient="auto")
        ET.SubElement(marker, "path", d="M0 0 L10 5 L0 10 Z", fill="#"+BLUE)
        for k, (kind, a,b,c,d,*rest) in enumerate(self.cells,2):
            x,y,w,h = [round(v*100) for v in (a,b,c,d)]
            if kind=="edge":
                cell=ET.SubElement(root,"mxCell",id=str(k),parent="1",edge="1",style=f"endArrow=block;strokeColor=#{BLUE};strokeWidth=2;")
                geo=ET.SubElement(cell,"mxGeometry",relative="1",**{"as":"geometry"})
                for xx,yy,key in [(x,y,"sourcePoint"),(w,h,"targetPoint")]:
                    ET.SubElement(geo,"mxPoint",x=str(xx),y=str(yy),**{"as":key})
                ET.SubElement(svg,"line",x1=str(x),y1=str(y),x2=str(w),y2=str(h),stroke="#"+BLUE,**{"stroke-width":"2","marker-end":"url(#tip)"})
            else:
                label,fill,ink,size=rest
                fs=round(size*100/72)
                style=f"rounded=0;whiteSpace=wrap;html=0;align=center;verticalAlign=middle;fillColor=#{fill};strokeColor=#{ink};fontColor=#{ink};fontFamily=Arial;fontStyle=1;fontSize={fs};"
                cell=ET.SubElement(root,"mxCell",id=str(k),parent="1",vertex="1",value=label,style=style)
                ET.SubElement(cell,"mxGeometry",x=str(x),y=str(y),width=str(w),height=str(h),**{"as":"geometry"})
                ET.SubElement(svg,"rect",x=str(x),y=str(y),width=str(w),height=str(h),fill="#"+fill,stroke="#"+ink)
                lines=label.splitlines()
                for j,line in enumerate(lines):
                    row=ET.SubElement(svg,"text",x=str(x+w/2),y=str(y+h/2+(j-(len(lines)-1)/2)*fs*1.12+fs*.34),fill="#"+ink,**{"text-anchor":"middle","font-family":"Arial, sans-serif","font-size":str(fs),"font-weight":"bold"})
                    row.text=line
        for xml,ext in [(mx,"drawio"),(svg,"svg")]:
            ET.indent(xml)
            ET.ElementTree(xml).write(dest/f"{self.name}.{ext}",encoding="utf-8",xml_declaration=True)


def implementation(slide, dest):
    d=Diagram(slide,"implementation_gap",1.28,.84)
    d.box(0,0,2.33,.80,"Floating-point model")
    d.edge(2.36,.40,3.05,.40)
    d.box(3.09,0,2.60,.80,"Encode and quantize")
    d.edge(5.72,.40,6.4,.40)
    d.box(6.44,0,2.46,.80,"Fixed-point C",PALE,GREEN)
    d.save(dest)


def pipeline(slide, dest):
    d=Diagram(slide,"tools_and_verification",1.36,2.44)
    for x,label in [(0,"DeepPoly\nForward bounds"),(3.13,"MILP / CBC\nBackward preimages"),(6.26,"Format search\nOne format per layer")]:
        d.box(x,0,2.64,.95,label)
    for x in [2.68,5.81]:
        d.edge(x,.475,x+.39,.475)
    d.edge(7.58,1.00,7.58,1.40)
    for x,label in [(6.26,"Generate integer C\nKernel and harnesses"),(3.13,"ESBMC + Z3\nBlock and rival checks"),(0,"Python composition\nChain checked boxes")]:
        d.box(x,1.47,2.64,.95,label,PALE,GREEN,14)
    for x in [6.21,3.08]:
        d.edge(x,1.945,x-.39,1.945)
    d.save(dest)


def blocks(slide,dest):
    d=Diagram(slide,"block_contracts",1.55,2.35)
    for row,beta in enumerate([5,2,1]):
        y=.06+.82*row
        d.box(.02,y,1.18,.53,f"β = {beta}","FFFFFF",BLUE,15)
        for i in range(10):
            group=i//beta
            x=1.48+.566*i+.085*group
            fill,ink=(TINT,BLUE) if group%2==0 else (PALE,GREEN)
            d.box(x,y,.53,.53,str(i+1),fill,ink,12)
        d.box(7.98,y,.89,.53,str(10//beta),"FFFFFF",BLUE,15)
    d.save(dest)
