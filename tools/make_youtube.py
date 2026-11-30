# YouTubeチャンネルのプロフィール写真とバナー
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
FR = "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc"
RED=(255,107,91); YEL=(255,201,60); MINT=(60,198,160); SKY=(61,169,224); GRAPE=(142,108,224); INK=(30,42,74); CREAM=(255,249,236)
f=lambda p,s: ImageFont.truetype(p,s)
# プロフィール写真（800x800、丸く切り抜かれる前提）
e=Image.open("images/photos/ernie.jpg").convert("RGB").resize((800,800), Image.LANCZOS)
e.save("youtube/profile.png")
# バナー 2560x1440（スマホで切れない安全範囲は中央 1546x423）
W,H=2560,1440
b=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(b)
# 上下の5色ライン
cols=[RED,YEL,MINT,SKY,GRAPE]
for i,c in enumerate(cols):
    d.rectangle([i*W/5,0,(i+1)*W/5,40],fill=c); d.rectangle([i*W/5,H-40,(i+1)*W/5,H],fill=c)
# 背景の丸
for (x,y,r,c) in [(330,420,140,YEL),(2250,1000,170,MINT),(2300,380,90,SKY),(260,1080,110,GRAPE)]:
    d.ellipse([x-r,y-r,x+r,y+r],fill=c)
cx,cy=W//2,H//2
d.text((cx,cy-95),"Ernie's English Academy",font=f(FB,110),fill=INK,anchor="mm")
d.text((cx,cy+40),"英語が苦手でも、先生が大好きになる。",font=f(FB,68),fill=RED,anchor="mm")
d.text((cx,cy+150),"柏の葉の教室 ／ 毎週土曜 19:15〜 オンラインESHA（Zoom）",font=f(FR,46),fill=INK,anchor="mm")
b.save("youtube/banner.jpg",quality=90)
# 確認用：スマホ表示範囲の切り出し
b.crop(((W-1546)//2,(H-423)//2,(W+1546)//2,(H+423)//2)).save("/tmp/banner_mobile.jpg")
b.resize((1280,720)).save("/tmp/banner_small.jpg")
