# CONTÉM SPOILERS. Prepara as variantes de cena e converte tudo para Amiga (320x200, 32 cores).
#   python3 tools/bia/arte.py
import os, sys
import numpy as np
from PIL import Image
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
sys.path.insert(0,os.path.join(R,'tools'))
from amigafy import amigafy
D=os.path.join(R,'adventures','nada-a-vista'); S=os.path.join(D,'art-src'); O=os.path.join(D,'art')
TMP='/tmp/bia-arte'; os.makedirs(TMP,exist_ok=True)
load=lambda n: np.array(Image.open(os.path.join(S,n+'.png')).convert('RGB'))
def save(a,n,**k):
    p=os.path.join(TMP,n+'.png'); Image.fromarray(a.clip(0,255).astype('uint8')).save(p)
    amigafy(p,**k).save(os.path.join(O,n+'.png'))
for n in ['queda','cabine','recife','algas','foto','camara','final']: save(load(n),n)

# alojamento: some a ilha da escotilha (não existe terra neste planeta)
a=load('alojamento'); a[270:319,1006:1128]=a[270:319,880:1002]; save(a,'alojamento')

# dípticos
c=load('casco-dip'); save(c[:638],'casco'); save(c[643:],'casco-tempestade')
f=load('fossa-dip'); cut=lambda z: z[24:584,:896]   # corta a lanterna do canto: a luz vem do olho da Bia, fora do quadro
dark=f[:640]; luz=f[640:]
save(cut(dark),'fossa'); save(cut(luz),'fossa-luz')
h,w=luz.shape[:2]; y,x=np.mgrid[0:h,0:w]; cx,cy=516,338
r=np.hypot(x-cx,(y-cy))/124; m=((r<1)|((abs(x-cx)<100)&(y>400)))&(y<474)
# pelo arco aberto já se vê um pedaço da sala: o abajur e o braço do sofá
g=np.array(Image.fromarray(load('sala')[230:810,780:1330]).resize((250,262),Image.BOX)).astype(float)
ab=luz.astype(float); full=ab.copy(); full[212:474,391:641]=g
sh=np.clip(1.25-np.hypot(x-cx,(y-cy))/124*.8,.25,1)[...,None]
ab[m]=(full*sh*1.25).clip(0,255)[m]; save(cut(ab),'fossa-aberta')

# porão: alagado, tapado, seco
p=load('porao-dip'); wet=p[:639]; dry=p[641:]
save(wet,'porao'); save(dry,'porao-seco')
t=wet.copy(); hh=min(len(wet),len(dry)); y,x=np.mgrid[0:hh,0:1024]
line=333-(x/272)*52               # linha d'água na parede da esquerda
reg=(x<300)&(y>120)&(y<line)
tint=(dry[:hh]*np.array([.50,.30,.32])).astype(int)
t2=t[:hh]; t2[reg]=tint[reg]
reg=(x<330)&(y>=line)&(y<350)
src=np.roll(np.roll(wet[:hh],-330,axis=1),-60,axis=0); t2[reg]=src[reg]
save(t2,'porao-tapado')

# popa: o caranguejo muda para uma panela de alumínio; depois a célula vai embora
q=load('popa').astype(int); save(q,'popa')
reg=np.zeros(q.shape[:2],bool); reg[770:945,392:640]=True
yy,xx=np.mgrid[0:q.shape[0],0:q.shape[1]]
sand=(q.min(2)>165)
claw=(q[...,0]>q[...,2]*1.9)&(q[...,0]>120)&(yy<825)
sel=reg&~claw&~(sand&((xx<405)|(xx>628)))
g=(q.mean(2)*.75+62); q2=q.copy(); q2[sel]=np.stack([g,g+4,g+12],2)[sel]; save(q2,'popa-panela')
q3=q2.copy(); z=q3[430:640,770:965]; q3[430:640,770:965]=(z*np.array([.32,.38,.5])).astype(int); save(q3,'popa-vazia')

# sala: quadro de cabeça para baixo e abajur apagado, nas quatro combinações
s=load('sala').astype(int)
def quadro(a):
    b=a.copy(); z=a[212:326,378:604]; b[212:326,378:604]=z[::-1,::-1]; return b
def apaga(a):
    yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]
    k=np.clip(1-np.hypot(xx-1055,yy-330)/620,0,1)[...,None]
    g=a.mean(2,keepdims=True)
    b=a*(1-.55*k)+g*(.10*k); b=b*np.array([.80,.84,.98])
    sol=(yy>800)&(xx>640)&(xx<1290)&(a[...,0]>200)&(a[...,2]<120)
    b[sol]=a[sol]; return b
save(s,'sala'); save(quadro(s),'sala-quadro'); save(apaga(s),'sala-escura'); save(apaga(quadro(s)),'sala-errada')
