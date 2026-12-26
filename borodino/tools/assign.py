"""Gán ảnh người dùng gửi (assets/user/all/10000442xx.jpg) vào mã khung hình → assets/k/<mã>.jpg"""
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]
MAP = {
 "K01": 212, "K02a": 214, "K02b": 265, "K03": 215, "K04a": 217, "K04b": 218, "K04c": 216, "K05a": 219, "K05b": 259,
 "K06": 220, "K07a": 221, "K07b": 222, "K08": 223, "K10": 225, "K11": 226, "K12": 227, "K13": 246, "K14": 229,
 "K15": 230, "K16a": 231, "K16b": 213, "K17": 233, "K18a": 234, "K18b": 235, "K19": 236, "K20a": 237, "K20b": 238,
 "K21": 242, "K22": 240, "K23": 251, "K24": 247, "K25a": 243, "K25b": 275, "K26": 244, "K29": 248, "K33a": 241,
 "K33b": 255, "K34": 253, "K35a": 252, "K35b": 239, "K36": 256, "K37": 257, "K38": 258, "K41": 261, "K42": 262,
 "K44a": 264, "K44b": 254, "K46": 266, "K47a": 250, "K47b": 269, "K47c": 272, "K50": 271, "K52": 273, "K53a": 232,
 "K53b": 274, "K56": 276, "K57": 277, "K58": 278, "K59": 280, "K60": 281, "K61": 282, "K62a": 283, "K62b": 284,
 "K62c": 279, "K63a": 285, "K63b": 286, "K63c": 287, "K64a": 288, "K64b": 289, "K68": 268,
 # chưa chắc — chờ chủ kênh xác nhận
 "X224": 224, "X228": 228, "X245": 245, "X249": 249, "X260": 260, "X270": 270,
}
out = ROOT / "assets" / "k"; out.mkdir(parents=True, exist_ok=True)
for code, n in MAP.items():
    Image.open(ROOT / "assets" / "user" / "all" / f"1000044{n}.jpg").convert("RGB").save(out / f"{code}.jpg", quality=95)
print(len(MAP), "ảnh")
