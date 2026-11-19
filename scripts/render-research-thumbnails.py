#!/usr/bin/env python3
"""Rebuild the homepage diagrams. Run from the repository root.

BBL traces derive from PDB 1W4H, model 1, chain A (45 CA atoms).
The bit patterns, diffusion particles and sequence-diversity motifs are illustrative.
No protein geometry is synthesised or perturbed.
"""
from pathlib import Path
import math,random,re,json
random.seed(18)

def svg(label,body):
 return f'<svg class="research-thumbnail research-diagram" viewBox="0 0 560 260" role="img" aria-label="{label}">\n{body}\n          </svg>'
def label(*args):
 return ''

def protein(tx,ty,scale=1):
 # Actual BBL alpha-carbon coordinates: PDB 1W4H, model 1, chain A.
 # Rotation and uniform scaling preserve the deposited geometry. Cubic curves
 # interpolate consecutive CA positions; depth controls drawing order and weight.
 source=json.loads(Path('static/images/research/bbl-1w4h-ca.json').read_text())
 xyz=[a['xyz'] for a in source['atoms']]
 centre=[sum(p[k] for p in xyz)/len(xyz) for k in range(3)]
 pts=[]
 for p in xyz:
  x,y,z=[p[k]-centre[k] for k in range(3)]
  y,z=y*math.cos(.4)-z*math.sin(.4),y*math.sin(.4)+z*math.cos(.4)
  x,z=x*math.cos(-.35)+z*math.sin(-.35),-x*math.sin(-.35)+z*math.cos(-.35)
  x,y=x*math.cos(1.0)-y*math.sin(1.0),x*math.sin(1.0)+y*math.cos(1.0)
  pts.append([x,-y,z])
 span=max(max(p[k] for p in pts)-min(p[k] for p in pts) for k in (0,1))
 factor=180/span
 pts=[[p[0]*factor,p[1]*factor,p[2]] for p in pts]
 # Centre the projected bounds within the same figure footprint.
 mid=[(max(p[k] for p in pts)+min(p[k] for p in pts))/2 for k in (0,1)]
 pts=[[p[0]-mid[0]+20,p[1]-mid[1],p[2]] for p in pts]
 depths=[p[2] for p in pts];zmin=min(depths);zspan=max(depths)-zmin
 paths=[]
 for i in range(len(pts)-1):
  p0,p1,p2,p3=pts[max(0,i-1)],pts[i],pts[i+1],pts[min(len(pts)-1,i+2)]
  c1=[p1[k]+(p2[k]-p0[k])/6 for k in (0,1)]
  c2=[p2[k]-(p3[k]-p1[k])/6 for k in (0,1)]
  d=f'M{p1[0]:.2f} {p1[1]:.2f}C{c1[0]:.2f} {c1[1]:.2f} {c2[0]:.2f} {c2[1]:.2f} {p2[0]:.2f} {p2[1]:.2f}'
  z=(p1[2]+p2[2])/2;weight=(z-zmin)/zspan
  paths.append((z,f'<path d="{d}" stroke="currentColor" stroke-width="{2.6+weight*1.7:.2f}" opacity="{.4+weight*.5:.2f}"/>'))
 parts=[f'<g transform="translate({tx} {ty}) scale({scale})" data-pdb="1W4H" data-model="1" data-chain="A" fill="none" stroke-linecap="round" stroke-linejoin="round">']
 parts.extend(p for _,p in sorted(paths))
 for i,p in enumerate(pts):
  if i%4==0:
   parts.append(f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="2.2" fill="{"#9a4f2e" if i%12==0 else "currentColor"}" stroke="#e7edf0" stroke-width=".7"/>')
 parts.append('</g>');return '\n'.join(parts)
# Bitstream -> noisy latent bits -> protein backbone.
bits='<g font-family="monospace" font-size="12" text-anchor="middle">'
for row,pattern in enumerate(['01101','10110','00101','11010']):
 for col,bit in enumerate(pattern):
  x,y=44+col*21,57+row*33
  bits+=f'<rect x="{x}" y="{y}" width="16" height="20" rx="2" stroke="currentColor" stroke-width="1" fill="{"currentColor" if bit=="1" else "none"}" opacity="{.8 if bit=="1" else .4}"/>'
  bits+=f'<text x="{x+8}" y="{y+14}" fill="{"#e7edf0" if bit=="1" else "currentColor"}">{bit}</text>'
bits+='</g>'
bits+='<g fill="none" stroke="currentColor" stroke-width="1.2" opacity=".25"><path d="M163 71C215 74 232 145 341 102"/><path d="M163 112C217 84 260 184 341 129"/><path d="M163 150C223 200 271 79 341 156"/><path d="M163 181C208 182 267 105 341 172"/></g>'
for _ in range(54):
 x=random.uniform(192,327);y=random.gauss(127,27)
 bits+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(1.2,2.5):.1f}" fill="{"#9a4f2e" if _%7==0 else "currentColor"}" opacity="{random.uniform(.18,.55):.2f}"/>'
bits+='<path d="M184 128H201M325 128H353l-7-5m7 5-7 5" fill="none" stroke="#9a4f2e" stroke-width="1.8"/>'
bits+=protein(421,131,.86)+label(100,232,'BITS')+label(270,232,'DIFFUSION')+label(444,232,'PROTEIN')
# Eight Gaussian components on a ring -> eight occupied checkerboard cells.
# Both endpoint distributions contain exactly 128 samples (16 per component).
# Intermediate times deliberately have a U-shaped density: 28 near each end
# and only four through the middle. These are illustrative, not paper results.
rng=random.Random(81)
bridge='<g fill="none" stroke="currentColor" stroke-width="1.1">'
for j in range(8):
 y0=78+j*14;y1=176-j*13
 bridge+=f'<path d="M151 {y0}C209 {y0-17} 343 {y1+17} 409 {y1}" opacity=".16"/>'
bridge+='</g><path d="M151 130C220 82 338 176 409 130" fill="none" stroke="#9a4f2e" stroke-width="1.6" opacity=".65"/>'
bridge+='<g data-distribution="eight-gaussians" data-point-count="128">'
for cluster in range(8):
 angle=2*math.pi*cluster/8
 cx,cy=96+51*math.cos(angle),130+51*math.sin(angle)
 bridge+=f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="14" fill="currentColor" fill-opacity=".035" stroke="currentColor" stroke-width=".8" stroke-opacity=".2"/>'
 for j in range(16):
  x,y=cx+rng.gauss(0,4.6),cy+rng.gauss(0,4.6)
  bridge+=f'<circle class="distribution-sample" cx="{x:.2f}" cy="{y:.2f}" r="1.7" fill="{"#9a4f2e" if j==0 else "currentColor"}" opacity=".65"/>'
bridge+='</g><g data-distribution="checkerboard" data-point-count="128">'
for row in range(4):
 for col in range(4):
  if (row+col)%2:continue
  x0,y0=416+col*24,82+row*24
  bridge+=f'<rect x="{x0}" y="{y0}" width="24" height="24" fill="currentColor" opacity=".07"/>'
  for j in range(16):
   # Stratified uniform samples make occupied and empty cells legible at icon size.
   x=x0+2+(j%4+rng.uniform(.15,.85))*5
   y=y0+2+(j//4+rng.uniform(.15,.85))*5
   bridge+=f'<circle class="distribution-sample" cx="{x:.2f}" cy="{y:.2f}" r="1.6" fill="{"#9a4f2e" if j==0 else "currentColor"}" opacity=".65"/>'
bridge+='</g><g data-distribution="bridge-samples" data-point-count="60">'
near=[.015+.17*(j/27)**2 for j in range(28)]
times=near+[.32,.44,.56,.68]+[1-t for t in reversed(near)]
for j,t in enumerate(times):
 x=170+220*t
 y=130+rng.gauss(0,16+10*math.sin(math.pi*t))
 bridge+=f'<circle class="bridge-sample" data-t="{t:.5f}" cx="{x:.2f}" cy="{y:.2f}" r="{2.1 if j%7==0 else 1.6}" fill="{"#9a4f2e" if j%7==0 else "currentColor"}" opacity="{.7 if j%7==0 else .4}"/>'
bridge+='</g>'
# Backbone -> branched amino-acid sequences, with a broad probability histogram.
fold=protein(101,125,.85)
fold+='<g fill="none" stroke="currentColor" stroke-width="1.4" opacity=".45"><path d="M192 121H226C251 121 252 66 280 66H309"/><path d="M226 121H309"/><path d="M226 121C251 121 252 176 280 176H309"/></g><path d="M184 121H222l-6-5m6 5-6 5" fill="none" stroke="#9a4f2e" stroke-width="1.8"/>'
# Abstract sequence tokens and diversity, deliberately without letters.
for row,y in enumerate([66,121,176]):
 for i in range(14):
  changed=(i+row*2)%5 in (1,3)
  fold+=f'<rect x="{317+i*13.5}" y="{y-5}" width="8" height="10" rx="1" fill="{"#9a4f2e" if changed else "currentColor"}" opacity="{.8 if changed else .5}"/>'
# Small, deliberately non-quantitative distribution bars beside the branching point.
fold+='<path d="M215 211H292" fill="none" stroke="currentColor" stroke-width="1" opacity=".35"/>'
for j,h in enumerate([9,16,22,19,25,17,12]):
 fold+=f'<path d="M{221+j*10} 208v-{h}" stroke="#9a4f2e" stroke-width="5" opacity="{.4+j*.06}"/>'
fold+=label(110,241,'BACKBONE')+label(254,241,'H', '#9a4f2e')+label(420,241,'SEQUENCES')
p=Path('index.html');s=p.read_text()
for href,art in [('https://arxiv.org/abs/2610.14349',svg('Binary tiles diffuse into a real BBL protein structure, traced from PDB 1W4H',bits)),('/research/entropy-across-the-bridge/',svg('Eight Gaussian clusters arranged in a circle flow to a checkerboard with 128 points in each field; bridge samples concentrate near both ends with few in the middle',bridge)),('/work/protein-inverse-folding/',svg('Real BBL protein structure from PDB 1W4H branching into sequence symbols, with an entropy distribution',fold))]:
 pattern=r'(<a class="research-card" href="'+re.escape(href)+r'"[^>]*>\s*)(?:<svg.*?</svg>|<img[^>]*>)'
 s,n=re.subn(pattern,lambda m:m[1]+art,s,count=1,flags=re.S);assert n==1
s=s.replace('<span class="research-authors">Georgios Batzolis et al.</span>','<span class="research-authors">Georgios Batzolis, Georgios Kontos, Bruno Trentini et al.</span>')
s=re.sub(r'"dateModified": "[0-9-]+"', '"dateModified": "2026-11-19"', s, count=1)
p.write_text(s)
p=Path('sitemap.xml');s=p.read_text().replace('<loc>https://trentini.fyi/</loc><lastmod>2026-11-18','<loc>https://trentini.fyi/</loc><lastmod>2026-11-19');p.write_text(s)
print('Updated three SVG illustrations and first three CoBit authors.')
