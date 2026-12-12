from pathlib import Path
import subprocess as sp,numpy as np,wave,imageio_ffmpeg as ff,json
from PIL import Image
sr=48000
a=np.zeros(sr*33//2)
for t,i,h in json.load(open('keys.json')):
 f=[261.63,293.66,329.63,349.23,392,440,493.88,523.25][i]
 x=np.arange(min(len(a)-round(t*sr),sr*2))/sr
 y=sum(v*np.sin(2*np.pi*f*r*x)*np.exp(-(3.2+r*.6)*x) for r,v in [(1,.66),(2.001,.28),(3.002,.12),(4.011,.08)])*np.minimum(1,x/.009)
 a[round(t*sr):round(t*sr)+len(x)]+=y
with wave.open('keys.wav','wb') as w:
 w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.tanh(a)*31000).astype('<i2').tobytes())
p='preview/piano/八键演示.mp4'
assert len(list(Path('pianoframes').glob('*.jpg')))==396
sp.run([ff.get_ffmpeg_exe(),'-loglevel','error','-y','-framerate','24','-i','pianoframes/%04d.jpg','-i','keys.wav','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','-c:a','aac','-b:a','192k',p],check=True)
frames=ff.read_frames(p);print(next(frames))
im=Image.new('RGB',(1024,576))
for i,frame in enumerate(frames):
 if i in [18,42,66,90,114,138,162,186,210,245,275,293,310,342,366,395]:
  k=[18,42,66,90,114,138,162,186,210,245,275,293,310,342,366,395].index(i)
  im.paste(Image.frombytes('RGB',(1152,648),frame).resize((256,144)),(k%4*256,k//4*144))
im.save('keyfilm.jpg',quality=94)
