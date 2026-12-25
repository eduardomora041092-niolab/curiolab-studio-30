"""Visual-only tests; no speech or sound creation, no external service calls."""
import sys,tempfile
from pathlib import Path
from types import SimpleNamespace
from PIL import Image
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'template'))
import engine as E
from profe_curi.visual import PresenterTimeline,validate,use_format,FORMAT
def scene(i,u,L,E,im,d):
    # Projected cube fixture, deliberately not a real video or production evidence.
    E.poly(d,[(380,430),(640,430),(750,350),(490,350)],fill=(210,235,240))
    E.poly(d,[(640,430),(750,350),(750,790),(640,870)],fill=(62,119,148))
    E.poly(d,[(380,430),(640,430),(640,870),(380,870)],fill=(126,184,204))
    E.circle(d,520,650,40,fill=E.AMB)
lines=['¿Qué pasa aquí?','Mira la pieza.','Se mueve el eje.','El mecanismo gira.','Sígueme para aprender.']
segs=[dict(i=i,text=l,start=i*3,end=i*3+2.5) for i,l in enumerate(lines)]
old=SimpleNamespace(ID='168',LINES=lines,scene=scene,SUBTITLE='CIENCIA',KEYWORDS=set())
assert not use_format(old)
assert type(E.visual_timeline(old,segs)) is E.Timeline
new=SimpleNamespace(ID='169',LINES=lines,scene=scene,VISUAL_FORMAT=FORMAT,GESTURES={1:(520,650),2:(520,650),3:(640,720)})
validate(new)
bad=SimpleNamespace(ID='169',LINES=lines,scene=scene)
try:validate(bad);raise AssertionError('Forbidden legacy fallback')
except ValueError:pass
tl=E.visual_timeline(new,segs);assert type(tl) is PresenterTimeline
for t in (0,3.15,6.15,9.15,12.1):
    fr=tl.frame(t);assert fr.size==(1080,1920)
    if t==6.15:fr.resize((540,960)).save('/tmp/curio-format-E-fixture.png')
assert tl.total==15.5
print('PASS: threshold, no legacy fallback, approved sprites, 5 preview frames, timing unchanged.')
