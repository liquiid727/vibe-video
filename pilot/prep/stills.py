from PIL import Image,ImageDraw
from pathlib import Path
import sys
fs=sorted(Path('output/playwright').glob('f[0-9]*.png'),key=lambda p:int(p.stem[1:]))
im=Image.new('RGB',(3*480,290*((len(fs)+2)//3)),'#6b7472')
for i,f in enumerate(fs):
 thumb=Image.open(f).resize((480,270))
 im.paste(thumb,(i%3*480,i//3*290))
 ImageDraw.Draw(im).text((i%3*480+8,i//3*290+271),str(round(int(f.stem[1:])/30,2)))
im.save('work/frames.jpg',quality=94)
