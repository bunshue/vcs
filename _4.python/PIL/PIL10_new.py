"""
PIL 新進

使用python進行數字圖片處理，還得安裝Pillow包。
雖然python里面自帶一個PIL（python images library), 但這個庫現在已經停止更新了，
所以使用Pillow, 它是由PIL發展而來的。

pip install Pillow

PIL中所涉及的基本概念有如下幾個：
通道（bands）
模式（mode）
尺寸（size）
坐標系統（coordinate system）
調色板（palette）
信息（info）
濾波器（filters）

1、  通道
彩色圖片 RGB 3通道
灰階圖片 1通道

2、  模式

圖像的模式定義了圖像的類型和像素的位寬。當前支持如下模式：

1：1位像素，表示黑和白，但是存儲的時候每個像素存儲為8bit。
L：8位像素，表示黑和白。
P：8位像素，使用調色板映射到其他模式。
RGB：3x8位像素，為真彩色。
RGBA：4x8位像素，有透明通道的真彩色。
CMYK：4x8位像素，顏色分離。
YCbCr：3x8位像素，彩色視頻格式。
I：32位整型像素。
F：32位浮點型像素。

3、  尺寸
4、  坐標系統

PIL使用笛卡爾像素坐標系統，坐標(0，0)位于左上角。
注意：坐標值表示像素的角；位于坐標（0，0）處的像素的中心實際上位于（0.5，0.5）。
坐標經常用于二元組（x，y）。
長方形則表示為四元組，前面是左上角坐標。
例如，一個覆蓋800x600的像素圖像的長方形表示為（0，0，800，600）。

5、  調色板

調色板模式 ("P")使用一個顏色調色板為每個像素定義具體的顏色值

6、  信息

使用info屬性可以為一張圖片添加一些輔助信息。這個是字典對象。
加載和保存圖像文件時，多少信息需要處理取決于文件格式。

7、  濾波器

對于將多個輸入像素映射為一個輸出像素的幾何操作，PIL提供了4個不同的采樣濾波器：

NEAREST：最近濾波。從輸入圖像中選取最近的像素作為輸出像素。它忽略了所有其他的像素。
BILINEAR：雙線性濾波。在輸入圖像的2x2矩陣上進行線性插值。注意：PIL的當前版本，做下采樣時該濾波器使用了固定輸入模板。
BICUBIC：雙立方濾波。在輸入圖像的4x4矩陣上進行立方插值。注意：PIL的當前版本，做下采樣時該濾波器使用了固定輸入模板。
ANTIALIAS：平滑濾波。這是PIL 1.1.3版本中新的濾波器。
對所有可以影響輸出像素的輸入像素進行高質量的重采樣濾波，以計算輸出像素值。
在當前的PIL版本中，這個濾波器只用于改變尺寸和縮略圖方法。

注意：在當前的PIL版本中，ANTIALIAS濾波器是下采樣（例如，將一個大的圖像轉換為小圖）時唯一正確的濾波器。
BILIEAR和BICUBIC濾波器使用固定的輸入模板，用于固定比例的幾何變換和上采樣是最好的。

Image模塊中的方法resize()和thumbnail()用到了濾波器。

PIL 之 resize()

image.resize(size, filter=None)

image_resize = im.resize((256,256))

對參數filter不賦值的話，方法resize()默認使用NEAREST濾波器。

image_resize0 = im.resize((256,256), Image.BILINEAR)
image_resize1 = im.resize((256,256), Image.BICUBIC)
image_resize2 = im.resize((256,256), Image.ANTIALIAS)

PIL 之 thumbnail()

image.thumbnail(size, filter=None)

>>>im.thumbnail((200,200))

這里需要說明的是，方法thumbnail()需要保持寬高比，對于size=(200,200)的輸入參數，其最終的縮略圖尺寸為(200, 112)。
對參數filter不賦值的話，方法thumbnail()默認使用NEAREST濾波器。如果要使用其他濾波器可以通過下面的方法來實現：

im.thumbnail((200,200),Image.BILINEAR)
im.thumbnail((200,200), Image.BICUBIC)
im.thumbnail((200,200), Image.ANTIALIAS)
"""

print("------------------------------------------------------------")  # 60個

import PIL
from PIL import Image

filename = "D:/_git/vcs/_4.python/_data/picture1.jpg"

print("------------------------------------------------------------")  # 60個

# 共同
import os
import sys
import time
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

font_filename = "D:/_git/vcs/_1.data/______test_files1/_font/msch.ttf"
# 設定中文字型及負號正確顯示
# 設定中文字型檔
plt.rcParams["font.sans-serif"] = "Microsoft JhengHei"  # 將字體換成 Microsoft JhengHei
# 設定負號
plt.rcParams["axes.unicode_minus"] = False  # 讓負號可正常顯示
plt.rcParams["font.size"] = 12  # 設定字型大小

print("------------------------------------------------------------")  # 60個
print(time.ctime())
print("------------------------------------------------------------")  # 60個

# 檔案轉換, webp 轉 png

from pathlib import Path

foldername = "./data/webp"

for webp_file in Path(foldername).glob("*.webp"):
    png_file = webp_file.with_suffix(".png")

    with Image.open(webp_file) as img:
        img.save(png_file, "PNG")

    print(f"{webp_file} -> {png_file}")

print("------------------------------")  # 30個

# 檔案轉換, webp 轉 jpg

from pathlib import Path

foldername = "./data/webp"

for webp_file in Path(foldername).glob("*.webp"):
    jpg_file = webp_file.with_suffix(".jpg")

    with Image.open(webp_file) as img:
        # JPG 不支援透明通道
        if img.mode in ("RGBA", "LA"):
            bg = Image.new("RGB", img.size, (255, 255, 255))
            bg.paste(img, mask=img.split()[-1])
            img = bg
        else:
            img = img.convert("RGB")

        img.save(jpg_file, "JPEG", quality=95)

    print(f"{webp_file} -> {jpg_file}")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

filename1 = "D:/_git/vcs/_1.data/______test_files1/_image_processing/red_300X300.bmp"
filename2 = "D:/_git/vcs/_1.data/______test_files1/_image_processing/green_300X300.bmp"

filename1 = "D:/_git/vcs/_1.data/______test_files1/picture2.jpg"
filename2 = "D:/_git/vcs/_1.data/______test_files1/picture1.bmp"

"""
平均雜湊（aHash）
ahash:          Average hash
hashfunc = imagehash.average_hash
感知雜湊（pHash）
phash:          Perceptual hash
hashfunc = imagehash.phash
差異雜湊（dHash）
dhash:          Difference hash
hashfunc = imagehash.dhash
小波雜湊（wHash）
whash-haar:     Haar wavelet hash
hashfunc = imagehash.whash
whash-db4:      Daubechies wavelet hash
imagehash.whash(image, mode='db4')
colorhash:      HSV color hash
hashmethod == 'crop-resistant':
crop-resistant: Crop-resistant hash
imagehash.crop_resistant_hash
"""
import imagehash

# 檔案 => PIL影像
image1 = Image.open(filename1)

# 檔案 => PIL影像
image2 = Image.open(filename2)

hash1 = imagehash.average_hash(image1)
hash2 = imagehash.average_hash(image2)

print("圖一的hash :", hash1)
print("圖二的hash :", hash2)

if hash1 == hash2:
    print("兩圖相同")
else:
    print("兩圖不同")

print("------------------------------------------------------------")  # 60個

filename = "D:/_git/vcs/_4.python/_data/picture1.jpg"
font_filename = "D:/_git/vcs/_1.data/______test_files5/taipei_sans_tc_beta.ttf"

print("------------------------------------------------------------")  # 60個

pre_html = """
<!DOCTYPE html>
<head>
<meta charset='utf-8'/>
</head>
<body>
<table>
"""

post_html = """
</table>
</body>
</html>
"""
"""
table_html = ""

source = input("請輸入來源資料夾：")
if os.path.exists(source):
    target = input("請輸入目標資料夾：")
    if not os.path.exists(target):
        os.mkdir(target)
        allfiles = os.listdir(source)
        for file in allfiles:
            filename, ext = os.path.splitext(file)
            filename = filename + "_s"
            targetfile = filename + ext
            image = Image.open(os.path.join(source, file))
            thumbnail = image.resize((320,200))
            #thumbnail.save(os.path.join(target, targetfile))
            image.close()
            thumbnail.close()
            print("{}-->{}".format(file, targetfile))
#以下的程式碼用來建立HTML索引檔的表格內容            
            table_html += "<tr><td><a href='{}'><img src='{}'></a></td></tr>".format(
                os.path.join("..", os.path.join(source, file)),
                targetfile)
#以上的程式碼用來建立HTML索引檔的表格內容
    else:
        print("目標資料夾已存在，無法進行。")
else:    
    print("找不到來源資料夾。")
html = pre_html + table_html + post_html
with open(os.path.join(target, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)
"""
print("------------------------------------------------------------")  # 60個

pre_html = """
<!DOCTYPE html>
<head>
<meta charset='utf-8'/>
</head>
<body>
<table>
<tr>
"""

post_html = """
</tr>
</table>
</body>
</html>
"""


table_html = ""
"""
source = input("請輸入來源資料夾：")
if os.path.exists(source):
    target = input("請輸入目標資料夾：")
    if not os.path.exists(target):
        os.mkdir(target)
        allfiles = os.listdir(source)
        for index, file in enumerate(allfiles):
            filename, ext = os.path.splitext(file)
            filename = filename + "_s"
            targetfile = filename + ext
            image = Image.open(os.path.join(source, file))
            thumbnail = image.resize((320,200))
            #thumbnail.save(os.path.join(target, targetfile))
            image.close()
            thumbnail.close()
            print("{}-->{}".format(file, targetfile))
#以下的程式碼用來建立HTML索引檔的表格內容         
            table_html += "<td><a href='{}'><img src='{}'></a></td>".format(
                os.path.join("..", os.path.join(source, file)),
                targetfile)
            if (index+1) % 3 == 0:
                table_html += "</tr><tr>"
#以上的程式碼用來建立HTML索引檔的表格內容
    else:
        print("目標資料夾已存在，無法進行。")
else:    
    print("找不到來源資料夾。")
html = pre_html + table_html + post_html
with open(os.path.join(target, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)
"""
print("------------------------------------------------------------")  # 60個

"""
def blue_to_red2(image_path):
    image = Image.open(image_path)
    pixels = image.load()

    for y in range(image.height):
        for x in range(image.width):
            r, g, b = pixels[x, y]

            #若該點的藍色成分明顯超過紅色及綠色,我們便將之視為藍色
            if b > r and b > g:
                #將藍色分轉為紅色
                pixels[x, y] = (b, g, r)
    image.show()

filename = 'D:/_git/vcs/_4.python/_data/picture1.jpg'    
blue_to_red2(filename)
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

filename = "D:/_git/vcs/_1.data/______test_files1/picture1.jpg"

from PIL import ImageEnhance

"""
二、ImageEnhance模塊的Color類
顏色增強類用于調整圖像的顏色均衡，在某種程度上類似控制彩色電視機。該類實現的增強接口如下：
ImageEnhance.Color(image) ⇒ Color enhancer instance
創建一個增強對象，以調整圖像的顏色。增強因子為0.0將產生黑白圖像；為1.0將給出原始圖像。
從前面的介紹，我們可以得知函數enhance()的參數factor決定著圖像的顏色飽和度情況。從0.1到0.5，再到0.8，2.0，圖像的顏色飽和度依次增大。
"""

image = Image.open(filename)
plt.imshow(image)
plt.title("原圖")
plt.show()

image_1 = ImageEnhance.Color(image).enhance(0.1)
plt.imshow(image_1)
plt.title("Color 0.1")
plt.show()

image_5 = ImageEnhance.Color(image).enhance(0.5)
plt.imshow(image_5)
plt.title("Color 0.5")
plt.show()

image_8 = ImageEnhance.Color(image).enhance(0.8)
plt.imshow(image_8)
plt.title("Color 0.8")
plt.show()

image_20 = ImageEnhance.Color(image).enhance(2.0)
plt.imshow(image_20)
plt.title("Color 2.0")
plt.show()

"""
三、ImageEnhance模塊的Brightness類
亮度增強類用于調整圖像的亮度。
ImageEnhance.Brightness(image)⇒ Brightnessenhancer instance
創建一個調整圖像亮度的增強對象。增強因子為0.0將產生黑色圖像；為1.0將保持原始圖像。
"""

# ImageEnhance.Brightness類的實例：

from PIL import ImageEnhance

image = Image.open(filename)
plt.imshow(image)
plt.title("原圖")
plt.show()

image_2 = ImageEnhance.Brightness(image).enhance(0.2)
plt.imshow(image_2)
plt.title("Brightness 0.2")
plt.show()

image_5 = ImageEnhance.Brightness(image).enhance(0.5)
plt.imshow(image_5)
plt.title("Brightness 0.5")
plt.show()

image_8 = ImageEnhance.Brightness(image).enhance(0.8)
plt.imshow(image_8)
plt.title("Brightness 0.8")
plt.show()

image_20 = ImageEnhance.Brightness(image).enhance(2.0)
plt.imshow(image_20)
plt.title("Brightness 2.0")
plt.show()

# 該函數enhance()的參數factor決定著圖像的亮度情況。從0.1到0.5，再到0.8，2.0，圖像的亮度依次增大。

"""
四、ImageEnhance模塊的Contrast類
對比度增強類用于調整圖像的對比度。類似于調整彩色電視機的對比度。
ImageEnhance.Contrast(image) ⇒ Contrast enhancer instance
創建一個調整圖像對比度的增強對象。增強因子為0.0將產生純灰色圖像；為1.0將保持原始圖像。
"""

# ImageEnhance.Contrast類的實例：

from PIL import ImageEnhance

image = Image.open(filename)
plt.imshow(image)
plt.title("原圖")
plt.show()

image_1 = ImageEnhance.Contrast(image).enhance(0.1)
plt.imshow(image_1)
plt.title("Contrast 0.1")
plt.show()

image_5 = ImageEnhance.Contrast(image).enhance(0.5)
plt.imshow(image_5)
plt.title("Contrast 0.5")
plt.show()

image_8 = ImageEnhance.Contrast(image).enhance(0.8)
plt.imshow(image_8)
plt.title("Contrast 0.8")
plt.show()

image_20 = ImageEnhance.Contrast(image).enhance(2.0)
plt.imshow(image_20)
plt.title("Contrast 2.0")
plt.show()

# 該函數enhance()的參數factor決定著圖像的對比度情況。從0.1到0.5，再到0.8，2.0，圖像的對比度依次增大。

"""
五、ImageEnhance模塊的Sharpness類
銳度增強類用于調整圖像的銳度。
ImageEnhance.Sharpness(image) ⇒ Sharpness enhancer instance
創建一個調整圖像銳度的增強對象。增強因子為0.0將產生模糊圖像；為1.0將保持原始圖像，為2.0將產生銳化過的圖像。
"""

# ImageEnhance.Sharpness類的實例：

from PIL import ImageEnhance

image = Image.open(filename)
plt.imshow(image)
plt.title("原圖")
plt.show()

image_0 = ImageEnhance.Sharpness(image).enhance(0.0)
plt.imshow(image_0)
plt.title("Sharpness 0.0")
plt.show()

image_20 = ImageEnhance.Sharpness(image).enhance(2.0)
plt.imshow(image_20)
plt.title("Sharpness 2.0")
plt.show()

image_30 = ImageEnhance.Sharpness(image).enhance(3.0)
plt.imshow(image_30)
plt.title("Sharpness 3.0")
plt.show()

# 該函數enhance()的參數factor決定著圖像的銳度情況。從0.0到2.0，再到3.0，圖像的銳度依次增大。

image = PIL.Image.open(filename)

# increasing the brightness 20%
new_image = PIL.ImageEnhance.Brightness(image).enhance(1.2)

# increasing the contrast 20%
new_image = PIL.ImageEnhance.Contrast(image).enhance(1.2)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

filename1 = "D:/_git/vcs/_4.python/_data/elephant.jpg"
filename2 = "D:/_git/vcs/_4.python/_data/picture1.jpg"

# 合成照片

imageA = Image.open(filename1)

imageB = Image.open(filename2)
imageB = imageB.convert("RGBA")
widthB, heightB = imageB.size

newimageB = imageB.resize((int(widthB * 0.2), int(heightB * 0.2)), Image.LANCZOS)

resultPicture = Image.new("RGBA", imageA.size, (0, 0, 0, 0))

resultPicture.paste(imageA, (0, 0))
resultPicture.paste(newimageB, (0, 0), newimageB)

img_name = f"tmp_combine.png"
resultPicture.save(img_name)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

from PIL import ImageDraw
from PIL import ImageFont

filename = "D:/_git/vcs/_4.python/_data/picture1.jpg"

img = Image.open(filename)

# img.show()

# 旋轉90度
# newImg = img.rotate(90)

# 模式轉換
# black or white [0,1]
# newImg = img.convert('1')
# black white gray
# newImg = img.convert('L')
# rgba
# newImg = img.convert("RGB")
# cmyk 印刷全彩
# newImg = img.convert("CMYK")

# 更改圖片尺寸(長寬)
# newImg = img.resize((500,1000),Image.LANCZOS)

# 嵌字，在照片加上文字
draw = ImageDraw.Draw(img)
font = ImageFont.truetype("Candara.ttf", 150)
color = "red"
text = "Write Some Message"

draw.text((50, 10), text, fill=color, font=font)

# newImg.show(draw.text)

img_name = f"tmp_draw_text.jpg"
# newImg.save(img_name)
img.save(img_name)

# newImg.save(img_name,"jpg")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 簡單去除浮水印的程式

from itertools import product

img = Image.open("data/watermark.jpg")
width, height = img.size
for pos in product(range(width), range(height)):
    if sum(img.getpixel(pos)[:3]) > 550:
        img.putpixel(pos, (255, 255, 255))
img.save("tmp_removewatermark.png")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

from PIL import ImageGrab

image = ImageGrab.grab().convert("L")  # 全螢幕截圖並轉成灰階
image.save('tmp_fullscreen.png')

data = image.load()
if data[260, 300] > 150:
    print('亮')
else:
    print('暗')

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

from PIL import Image
from PIL import ImageFilter

filename = 'D:/_git/vcs/_4.python/_data/picture1.jpg'

img = Image.open(filename)       #開啟檔案
img.show()                           #顯示檔案

blur_img = img.filter(ImageFilter.GaussianBlur)  #過濾波器
blur_img.save("tmp_aaaaa.jpg")      #存檔
blur_img.show()                     #顯示檔案

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個



print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個



print("------------------------------------------------------------")  # 60個
print("作業完成")
print("------------------------------------------------------------")  # 60個
sys.exit()

# 6060
print("------------------------------------------------------------")  # 60個
# 3030
print("------------------------------")  # 30個
# 1515
print("---------------")  # 15個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
"""
print("PIL_ginput")

filename = 'D:/_git/vcs/_4.python/_data/picture1.jpg'

# 檔案 => PIL影像 => numpy陣列
im = np.array(Image.open(filename))
plt.imshow(im)

print('請點擊3個點')
x = plt.ginput(3)
print('你已點擊:', x)
plt.show()
"""
print("------------------------------------------------------------")  # 60個
"""
filename = 'D:/_git/vcs/_4.python/_data/picture1.jpg'

chiling = Image.open(filename)
chiling.show()

#使用濾鏡。

from PIL import ImageFilter

chiling.filter(ImageFilter.EMBOSS).show()
chiling.filter(ImageFilter.CONTOUR).show()

#圖像剪裁和粘貼。

rect = 220, 690, 265, 740 
watch = chiling.crop(rect)
watch.show()
blured_watch = watch.filter(ImageFilter.GaussianBlur(4))
chiling.paste(blured_watch, (220, 690))
chiling.show()

#生成鏡像。

chiling2 = chiling.transpose(Image.FLIP_LEFT_RIGHT)
chiling2.show()

#生成縮略圖。

width, height = chiling.size
width, height = int(width * 0.4), int(height * 0.4)
chiling.thumbnail((width, height))

#合成圖片。

frame = Image.open(filename)
frame.show()
frame.paste(chiling, (210, 150))
frame.paste(chiling2, (522, 150))
frame.show()
"""
print("------------------------------------------------------------")  # 60個

filename = (
    "D:/_git/vcs/_1.data/______test_files1/__pic/_image_processing/pic6_childrenb.png"
)

image_width = 800

img = Image.open(filename)
w, h = img.size
print(img.size)

img = img.resize((image_width, int(image_width / float(w) * h)))

img.save("aaaaa.png")
print("<{}> resize 完成!".format(filename))
img.close()

print("------------------------------------------------------------")  # 60個

"""
import glob
import os
import threading

PREFIX = 'thumbnails'

def generate_thumbnail(infile, size, format='PNG'):
    #生成指定圖片文件的縮略圖
	file, ext = os.path.splitext(infile)
	file = file[file.rfind('/') + 1:]
	outfile = f'{PREFIX}/{file}_{size[0]}_{size[1]}.{ext}'
	img = Image.open(infile)
	img.thumbnail(size, Image.ANTIALIAS)
	img.save(outfile, format)

def main():
	if not os.path.exists(PREFIX):
		os.mkdir(PREFIX)
	# 撈出單層png檔
	for infile in glob.glob('images/*.png'):
		for size in (32, 64, 128):
            # 創建並啟動線程
			threading.Thread(
				target=generate_thumbnail, 
				args=(infile, (size, size))
			).start()
			
main()
"""
print("------------------------------------------------------------")  # 60個

filename = "D:/_git/vcs/_4.python/_data/picture1.jpg"
# filename = 'D:/_git/vcs/_1.data/______test_files1/__pic/_gif/SpongeBob.gif'

img = Image.open(filename)
print(img.mode)

# 01   Img_8 = img.convert("P")
# 02   Img_8.save('xxx.png')

