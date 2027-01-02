import sys; sys.path[:0]=['/home/user/Nct/tools','/home/user/Nct/shorts']
import importlib,cadence,numpy as np
S=importlib.import_module(sys.argv[1]); C=sys.argv[2]
P=cadence.plan('src_raw.mp4',S.CROP,S.SHOTS,30,cache='t_cad.npz')
import cv2
c=cv2.VideoCapture(C); g=[]
while True:
    ok,f=c.read()
    if not ok: break
    g.append(cv2.cvtColor(cv2.resize(f,(135,240),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(float)[:, 12:])
d=np.array([0]+[np.abs(a-b).mean() for a,b in zip(g,g[1:])]); still=d<0.35
for (n,s0,s1,v),p in zip(S.SCENES,P):
    t0=S.AT[n]; L=(s1-s0)/v; r=np.array([q[1]/30 for q in p]); gap=np.diff(r)/v if len(r)>1 else np.array([0])
    a,b=int(t0*60),int((t0+L)*60); run=m=0
    for x in still[a:b]: run=run+1 if x else 0; m=max(m,run)
    print(f"{n:8s} {t0:5.1f} L={L:4.2f} v={v:.2f} hinh/s={len(p)/L:4.1f} gap max={gap.max()*1000:4.0f}ms  dung yen={100*still[a:b].mean():3.0f}% dai nhat={m/60:4.2f}s  doi TB={d[a:b].mean():4.1f}")
