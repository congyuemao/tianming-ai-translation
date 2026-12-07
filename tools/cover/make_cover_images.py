"""封面、封底照片处理：裁切、放大到印刷尺寸、加细颗粒、映射成双色调。

用法：python -I tools/cover/make_cover_images.py
输入：tools/cover/src/ 下两张 Wikimedia Commons 公有领域照片（来源见 tools/cover/README.md）
输出：tools/cover/cover_photo.jpg、tools/cover/back_photo.jpg
"""
from pathlib import Path
import random
from PIL import Image, ImageFilter, ImageOps

here = Path(__file__).resolve().parent
W, H = 1890, 2717  # 160 × 230 mm @ 300 dpi

def hexrgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def gradient_map(img, stops):
    """stops: [(位置0-1, '#rrggbb'), ...]，按灰度映射颜色。"""
    stops = [(p, hexrgb(c)) for p, c in stops]
    lut = []
    for ch in range(3):
        for v in range(256):
            x = v / 255
            for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
                if p0 <= x <= p1:
                    t = 0 if p1 == p0 else (x - p0) / (p1 - p0)
                    lut.append(round(c0[ch] + (c1[ch] - c0[ch]) * t))
                    break
    rgb = Image.merge('RGB', (img, img, img))
    return rgb.point(lut)

def prepare(src, box, size, contrast_cutoff=1.5, grain=10, seed=7):
    im = Image.open(here / 'src' / src).convert('L').crop(box)
    im = im.resize(size, Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=3, percent=60, threshold=2))
    im = ImageOps.autocontrast(im, cutoff=contrast_cutoff)
    rnd = random.Random(seed)
    noise = Image.effect_noise(size, grain).convert('L')
    im = Image.blend(im, noise, 0.06)
    del rnd
    return im

STOPS = [(0.0, '#0d1820'), (0.30, '#1d2c35'), (0.55, '#8f2f22'), (0.78, '#d9672f'), (0.92, '#f0c48a'), (1.0, '#f6ead6')]

# 封面：钢厂浇铸（828×1038），按 160:230 裁去左右，保留左侧工人和中间钢水包
steel = prepare('To_outperform_the_steelmaking_plan.jpg', (40, 0, 762, 1038), (W, H))
gradient_map(steel, STOPS).save(here / 'cover_photo.jpg', quality=90, dpi=(300, 300))

# 封底：土高炉群（865×1031），同样比例裁切
furn = prepare('Soil_blast_furnaces.jpg', (74, 0, 791, 1031), (W, H), grain=12, seed=11)
gradient_map(furn, [(0.0, '#0d1820'), (0.40, '#24333c'), (0.70, '#6e3a2c'), (0.90, '#c9a07a'), (1.0, '#efe3cf')]).save(here / 'back_photo.jpg', quality=90, dpi=(300, 300))
print('ok')
