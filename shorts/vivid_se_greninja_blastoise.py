"""RayquazaMG #10 — KIỂU MỚI (chủ kênh chốt 12/2026): không vẽ lại (bỏ truyện tranh / pixel), chỉ làm ĐẬM MÀU + NÉT so với gốc,
nhanh/chậm từng cảnh + cắt đoạn thừa (SCENES trong se_greninja_blastoise.py), chữ kiểu BÌNH LUẬN VIÊN trận đấu.
  python3 tools/manga_video.py shorts/vivid_se_greninja_blastoise.py [preview]"""
import os, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_C = runpy.run_path(f"{ROOT}/shorts/comic_se_greninja_blastoise.py")
globals().update({k: v for k, v in _C.items() if k.isupper()})
L = _C["L"]
OUT = _C["OUT"].replace(".mp4", "_vivid.mp4")
STYLE = "vivid"
STYLE_OPTS = dict(sat=1.3, con=1.06, gamma=0.96, clahe=1.6,
                  subject=dict(sat=1.35, val=0.92, models=("isnet-anime", "u2netp")))   # nhân vật đậm màu hơn nền
ESRGAN = True
ESRGAN_FULL = False
SHARPEN = 0.6
# chữ bình luận trận đấu (mỗi cảnh 1–2 dòng, theo đúng diễn biến)
TEXT = (L(0.0, S[1], "AND WE'RE UNDERWAY!", YEL, "GRENINJA DIVES IN", CYAN, s1=104, s2=96, d=0.6)
        + L(S[1], S[2], "BLASTOISE ANSWERS", CYAN, "WITH HYDRO PUMP!", WHITE, s1=104, s2=96, d=0.5)
        + L(S[2], S[3], "WHAT A DODGE!", YEL, "SHURIKEN INCOMING", CYAN, s1=110, s2=96, d=0.5)
        + L(S[3], S[4], "DIRECT HIT...", RED, "BUT BLASTOISE TANKS IT!", WHITE, s1=110, s2=88, d=0.4)
        + L(S[4], S[5], "WAIT - HOW MANY", WHITE, "GRENINJAS ARE THERE?!", PUR, s1=104, s2=92, d=0.5)
        + L(S[5], S[6], "BLASTOISE STAYS CALM", CYAN, "SHELL SPIN DEFENSE!", WHITE, s1=100, s2=92, d=0.6)
        + L(S[6], S[7], "A TIDAL WAVE!", CYAN, "GRENINJA ESCAPES", WHITE, s1=110, s2=96, d=0.4)
        + L(S[7], S[8], "UP CLOSE NOW", YEL, "NEITHER BACKS DOWN", WHITE, s1=110, s2=96, d=0.4)
        + L(S[8], S[9], "UNBELIEVABLE!", RED, "BLASTOISE SENT FLYING", WHITE, s1=110, s2=92, d=0.5)
        + L(S[9], S[10], "HE'S BACK UP!", CYAN, "THIS ISN'T OVER", RED, s1=110, s2=96, d=0.6)
        + L(S[10], S[11], "GRENINJA LOCKS IN...", RED, s1=104)
        + L(S[11], S[12], "BOTH CHARGING UP", YEL, "FOR THE FINAL BLOW", RED, s1=104, s2=96, d=0.5)
        + L(S[12], S[12] + 1.1, "IT CONNECTS!!!", YEL, s1=124)
        + L(S[12] + 1.1, None, "BLASTOISE IS DOWN!", CYAN, "GRENINJA WINS IT!", YEL, s1=104, s2=104, d=0.8))
