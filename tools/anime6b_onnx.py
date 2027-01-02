"""Bộ làm nét chuyên anime Real-ESRGAN x4plus_anime_6B (từ #23, nét ~2 lần bộ cũ, chậm ~3 lần): tải trọng số từ trang chính thức rồi đổi sang ONNX.
  python3 tools/anime6b_onnx.py      → /root/models/anime6b/a6b_x4.onnx (dùng trong cấu hình: ESRGAN_MODEL = "anime6b")"""
import os, urllib.request
DIR = "/root/models/anime6b"; PTH = f"{DIR}/a6b.pth"; os.makedirs(DIR, exist_ok=True)
if not os.path.exists(PTH):
    urllib.request.urlretrieve("https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth", PTH + ".tmp"); os.replace(PTH + ".tmp", PTH)
import torch,torch.nn as nn,torch.nn.functional as F
class D(nn.Module):
    def __init__(s,n=64,g=32):
        super().__init__();[setattr(s,f'conv{i+1}',nn.Conv2d(n+i*g,g if i<4 else n,3,1,1)) for i in range(5)]
    def forward(s,x):
        L=[x]
        for i in range(4):L.append(F.leaky_relu(getattr(s,f'conv{i+1}')(torch.cat(L,1)),.2))
        return s.conv5(torch.cat(L,1))*.2+x
class R(nn.Module):
    def __init__(s):super().__init__();s.rdb1=D();s.rdb2=D();s.rdb3=D()
    def forward(s,x):return s.rdb3(s.rdb2(s.rdb1(x)))*.2+x
class N(nn.Module):
    def __init__(s):
        super().__init__();c=lambda a,b:nn.Conv2d(a,b,3,1,1)
        s.conv_first=c(3,64);s.body=nn.Sequential(*[R() for _ in range(6)]);s.conv_body=c(64,64);s.conv_up1=c(64,64);s.conv_up2=c(64,64);s.conv_hr=c(64,64);s.conv_last=c(64,3)
    def forward(s,x):
        f=s.conv_first(x);f=f+s.conv_body(s.body(f));l=lambda t:F.leaky_relu(t,.2)
        f=l(s.conv_up1(F.interpolate(f,scale_factor=2.,mode='nearest')));f=l(s.conv_up2(F.interpolate(f,scale_factor=2.,mode='nearest')))
        return s.conv_last(l(s.conv_hr(f)))
d=torch.load('/root/models/anime6b/a6b.pth',map_location='cpu',weights_only=True);m=N().eval();m.load_state_dict(d.get('params_ema',d))
torch.onnx.export(m,torch.rand(1,3,64,64),'/root/models/anime6b/a6b_x4.onnx',input_names=['image'],output_names=['out'],dynamic_axes={'image':{2:'h',3:'w'},'out':{2:'H',3:'W'}},opset_version=17,dynamo=False)
