import cv2,numpy as np,subprocess,sys,os,re
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
s=open('canh.py').read(); NO=eval(re.search(r'NO=(\[.*?\])\nOCT',s,re.S).group(1),dict(VANG=0,HONG=0,XANH=0,TRANG=0,CAM=0))
SR=48000; N=int(12*SR); L=np.zeros((N+SR*3,2)); rg=np.random.default_rng(3)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def dat(t,x,pan,g):
    i=int(max(t,0)*SR); x=x[int(max(-t,0)*SR):]; e=min(len(L),i+len(x)); x=x[:e-i]; L[i:e,0]+=x*g*(1-pan)**.5; L[i:e,1]+=x*g*pan**.5
for t0,x,y,r,c in NO:
    p=min(.85,max(.15,x/941)); t=np.arange(int(.5*SR))/SR; f=1500+1500*(t/.5)
    dat(t0-.5,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/.5)**2,p,.035)
    t=np.arange(int(1.3*SR))/SR; bum=np.sin(2*np.pi*(62*t+30*(1-np.exp(-14*t))/14*4))*np.exp(-6*t)+bp(rg.standard_normal(len(t)),60,1100)*np.exp(-9*t)*1.6
    dat(t0,bum,p,.42*r)
    t=np.arange(int(1.7*SR)); cr=np.zeros(len(t)); k=rg.integers(int(.25*SR),len(t)-900,130)
    for i in k: cr[i:i+500]+=rg.standard_normal(500)*np.exp(-np.arange(500)/70)*rg.uniform(.2,1)*np.exp(-i/SR*1.3)
    dat(t0,bp(cr,2200,9000),p,.30)
def chuong(t0,f,g):   # chuong nhe luc hien chu
    t=np.arange(int(2.2*SR))/SR; dat(t0,sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(2.2+k))*a for k,a in ((1,1),(2.76,.35),(5.4,.12))),.5,g)
for i,f in enumerate((523.25,659.25,783.99,1046.5)): chuong(9.0+i*.16,f,.11)
t=np.arange(int(.35*SR))/SR; dat(1.65,bp(rg.standard_normal(len(t)),300,2500)*np.sin(np.pi*t/.35)**2,.5,.22)
L=L[:N]; L*=np.minimum(1,np.arange(N,0,-1)/(SR*.6))[:,None]; L=np.tanh(L*1.1); L*=.85/np.abs(L).max(); wavfile.write('am.wav',SR,(L*32767).astype(np.int16))
W,H=1080,1920; F=lambda z:ImageFont.truetype('../nm/font/pacifico.ttf',z)
def chu(lines):
    im=Image.new('RGBA',(W,H)); sh=im.copy(); d=ImageDraw.Draw(im); q=ImageDraw.Draw(sh)
    for tx,z,y in lines:
        f=F(z); b=d.textbbox((0,0),tx,font=f); x=(W-b[2]+b[0])//2-b[0]
        q.text((x,y+5),tx,font=f,fill=(0,0,0,230),stroke_width=12,stroke_fill=(20,8,40,220)); d.text((x,y),tx,font=f,fill=(255,224,130,255),stroke_width=3,stroke_fill=(150,30,30,255))
    a=np.array(Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)),im)).astype(np.float32); return a
TX=chu([("Chúc mừng năm mới",100,95),("2027",150,215)]); 
def glow(i):
    f=i.astype(np.float32)/255; b=np.clip(f-.80,0,1)*1.8; k=cv2.resize(b,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)
    return np.clip(f+cv2.resize(.32*cv2.GaussianBlur(k,(0,0),2.5)+.28*cv2.GaussianBlur(k,(0,0),9),(f.shape[1],f.shape[0])),0,1)
if __name__=='__main__':
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -i am.wav -c:v libx264 -preset slow -b:v 2000k -maxrate 3000k -bufsize 4600k -pix_fmt yuv420p -c:a aac -b:a 128k -af loudnorm=I=-18:TP=-1.5 -ar 48000 -shortest -movflags +faststart 3d-chuc-mung-nam-moi.mp4'.split(),stdin=subprocess.PIPE)
    for f in range(288):
        i=glow(cv2.resize(cv2.imread(f'kh/{f:04d}.jpg'),(W,H),interpolation=cv2.INTER_LANCZOS4))*255; t=f/24-9.0
        if t>0:
            k=min(1,t/.35); sc=1+.18*(1-k)**2*np.cos(k*4); M=np.float32([[sc,0,W/2*(1-sc)],[0,sc,230*(1-sc)]]); o=cv2.warpAffine(TX,M,(W,H)); a=o[...,3:]/255*k; i=i*(1-a)+o[...,2::-1]*a
        p.stdin.write(i.clip(0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
