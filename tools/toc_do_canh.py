# tốc độ theo số hình vẽ thật: v = clip(23 / hình vẽ mỗi giây gốc, lo, hi); cảnh chớp (≤5 khung) = 1.0
import sys,re; sys.path[:0]=['/home/user/Nct/tools','/home/user/Nct/shorts']
import importlib,cadence,numpy as np
mod=sys.argv[1]; lo,hi=1.06,1.22; S=importlib.import_module(mod)
P=cadence.plan('src_raw.mp4',S.CROP,S.SHOTS,30,cache='t_cad.npz'); new={}
keep=set(sys.argv[2].split(',')) if len(sys.argv)>2 else set()
for (n,a,b,v),p in zip(S._S,P):
    r=len(p)/((b-a-2)/30) if b-a>5 else 0
    new[n]=v if n in keep else max(v,1.0 if b-a<=5 else round(float(np.clip(23/r,lo,hi)),2))
f=f'/home/user/Nct/shorts/{mod}.py'; s=open(f).read()
for n,a,b,v in S._S:
    s,k=re.subn(rf'\("{n}", {a}, {b}, [0-9.]+\)',f'("{n}", {a}, {b}, {new[n]:.2f})',s); assert k==1,n
open(f,'w').write(s)
print(' '.join(f"{n}:{v:.2f}>{new[n]:.2f}" for n,_,_,v in S._S)); old=S.END; print('cu',old,'moi',round(sum((b-a)/30/new[n] for n,a,b,_ in S._S),2))
