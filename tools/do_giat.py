"""Đo độ giật của video 60 khung/giây: python3 tools/do_giat.py video.mp4 → % khung khựng / vọt + các giây xấu nhất.
Chuẩn #16 bản sửa: khựng + vọt chỉ còn vài % (bản cũ 10,7% / 5,5%). Vùng hình 4:5: y 345–1675."""
# tốc độ chuyển động (px ở thang 1080) giữa các khung liên tiếp của video 60 khung/giây, vùng hình
import cv2,numpy as np,sys
from multiprocessing import Pool
V=sys.argv[1]
def work(a):
    s,e=a; cv2.setNumThreads(1); c=cv2.VideoCapture(V); c.set(cv2.CAP_PROP_POS_FRAMES,max(0,s-1))
    D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); p=None; r=[]
    for i in range(max(0,s-1),e):
        ok,f=c.read()
        if not ok:break
        g=cv2.cvtColor(cv2.resize(f[345:1675],(270,332),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
        if p is not None and i>=s:
            w=D.calc(p,g,None)*4; m=np.hypot(w[...,0],w[...,1])
            r.append((i,np.median(m),m.mean(),np.percentile(m,90),np.median(w[...,0]),np.median(w[...,1]),np.abs(g.astype(float)-p).mean()))
        p=g
    return r
if __name__=='__main__':
    n=int(cv2.VideoCapture(V).get(7)); q=np.linspace(0,n,17).astype(int)
    with Pool(4) as P: R=np.array(sum(P.map(work,list(zip(q[:-1],q[1:])),chunksize=1),[]))
    v=np.zeros(int(R[-1,0])+1); v[R[:,0].astype(int)]=R[:,2]; n=len(v)
    med=np.array([np.median(v[max(0,i-6):i+7]) for i in range(n)])
    st=(v<.35*med)&(med>2); sp=(v>2.2*med)&(v>6)&(med>1)
    print(f"khựng {100*st.mean():.1f}%  vọt {100*sp.mean():.1f}%")
    bad=sorted(((int((st|sp)[s:s+60].sum()),s//60) for s in range(0,n,60)),reverse=True)[:8]
    print("xấu nhất (số khung/giây thứ):",bad)
