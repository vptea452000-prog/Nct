"""Cấu hình: 'Dinosaur body parts that shouldn't exist' — bản tiếng Anh giọng thách thức + bình luận cá nhân."""
CHANNEL = "FACTFOSSIL"
CHANNEL_Y = 1700
ZOOM_CY = 960
TEXT_BAND = (880, 1210)                       # dải chữ gốc
TEXT_SEGMENTS = [(0, 2.0), (2.0, 3.93), (3.93, 5.77), (5.77, 6.87), (6.87, 10.73), (10.73, 14.63),
                 (14.63, 18.53), (18.53, 22.43), (22.43, 26.33), (26.33, 27.6)]
SHOTS = [(0, 2.0), (2.0, 3.93), (3.93, 5.77), (5.77, 6.87), (6.87, 8.87), (8.87, 10.73), (10.73, 12.73), (12.73, 14.63),
         (14.63, 16.63), (16.63, 18.53), (18.53, 20.53), (20.53, 22.43), (22.43, 24.43), (24.43, 26.33), (26.33, 27.45)]
# (phách bắt đầu, số phách, cảnh) — nhạc ~90 BPM, 1 ô nhịp = 4 phách ≈ 2,66 s
PLAN = [(0, 2, 0), (2, 2, 1), (4, 2, 2), (6, 2, 3)] + \
       [(8 + 8 * k + j * 4, 4, 4 + 2 * k + j) for k in range(5) for j in range(2)] + [(48, 6, 14)]
END_BEAT = 54
TAIL = 1.0
RED = (255, 64, 52); YEL = (255, 214, 74); WHITE = (255, 255, 255)

def entry(b0, name, fact, comment, emo):
    return {"from": b0, "to": b0 + 8, "top": 940, "items": [
        {"text": name, "size": 62, "font": "xb", "color": RED, "stroke": 5, "gap": 22},
        {"text": fact, "size": 48, "font": "b", "color": WHITE, "at": b0 + 1, "fade": 0.3, "gap": 26},
        {"text": comment, "size": 42, "font": "bi", "color": YEL, "emoji": emo, "at": b0 + 4, "fade": 0.35}]}

TEXT = [
    {"from": 0, "to": 8, "top": 880, "items": [
        {"text": "These dinosaur parts look", "size": 54, "font": "b", "gap": 4},
        {"text": "PHOTOSHOPPED", "size": 70, "font": "xb", "color": RED, "emoji": "🤯", "stroke": 5, "gap": 34}]},
    {"from": 2, "to": 4, "top": 1072, "items": [{"text": "Bet you've never seen these", "size": 46, "emoji": "👀"}]},
    {"from": 4, "to": 6, "top": 1072, "items": [{"text": "Spoiler: they were all REAL", "size": 46}]},
    {"from": 6, "to": 8, "top": 1072, "items": [{"text": "Wait for the last one", "size": 46, "emoji": "💀"}]},
    entry(8, "THERIZINOSAURUS", "Claws up to 3 feet long", "And it ate PLANTS. Make it make sense", "😭"),
    entry(16, "PARASAUROLOPHUS", "Its hollow crest worked like a trumpet", "A walking trombone. Honestly iconic", "🎺"),
    entry(24, "ANKYLOSAURUS", "A bone tail club that could break bones", "Imagine getting hit by THAT", "💀"),
    entry(32, "STEGOSAURUS", "As long as a bus, with a walnut-sized brain", "Big body, tiny brain... relatable?", "😅"),
    entry(40, "NIGERSAURUS", "500+ teeth, replaced every 2 weeks", "Nature's lawnmower. No notes", "🌿"),
    {"from": 48, "to": None, "top": 920, "items": [
        {"text": "Which one is the craziest?", "size": 60, "font": "xb", "emoji": "👇", "stroke": 5, "gap": 26},
        {"text": "Tell me in the comments", "size": 46, "font": "b", "color": YEL, "at": 49, "fade": 0.3}]},
]
PREVIEW_BEATS = [3, 7, 9, 21, 29, 41, 49]
