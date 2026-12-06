#!/usr/bin/env python3
"""字幕样式的唯一归属：烧录版（PIL→透明 PNG）与软字幕版（ASS）共用同一套参数。

改字幕外观（字体 / 字号 / 描边 / 位置 / 颜色）只改这个文件，两条产物不会漂移。
"""
from __future__ import annotations

# —— 字体文件（macOS 系统字体）——
FONT_EN = "/System/Library/Fonts/HelveticaNeue.ttc"
FONT_CN = "/System/Library/Fonts/Supplemental/Songti.ttc"
FONT_EN_INDEX = 1
FONT_CN_INDEX = 1

# —— 字号 / 描边：按画面宽度等比 ——
EN_SIZE_RATIO = 0.030
CN_SIZE_RATIO = 0.024
EN_STROKE_RATIO = 5 / 1344
CN_STROKE_RATIO = 4 / 1344

# —— 纵向位置：按画面高度等比 ——
BASE_Y_RATIO = 0.172   # 英文行顶边距画面底边
CN_GAP_RATIO = 0.075   # 中文行相对英文行再下移

# —— 颜色 ——
TEXT_RGBA = (255, 255, 255, 255)
STROKE_RGBA = (0, 0, 0, 255)

# —— ASS 用的字体族名（对应上面的字体文件；跨平台播放器找不到会自行回退）——
ASS_FONT_EN = "Helvetica Neue"
ASS_FONT_CN = "Songti SC"

# —— 超宽自动缩字号（英文行）——
# 英文在上只有一行，折两行会压到中文行（纵向位置是按单行排的），所以超宽时选择**等比缩字号**。
# 基准字号下量宽超过画面宽度的 EN_MAX_WIDTH_RATIO 就缩，下限 EN_MIN_SIZE_RATIO × 基准字号；
# **不超宽的句子一个像素都不变**（策略只在这里，烧录版与软字幕版共用，别在两处各写一套）。
EN_MAX_WIDTH_RATIO = 0.98
EN_MIN_SIZE_RATIO = 0.60

# —— ASS 字号补偿（只影响软字幕版，不影响烧录版）——
# 播放器（libass）拿到的字体和 PIL 不是同一个字面：
#   * 英文：本机 libass 解析不到 "Helvetica Neue"，回退到系统默认字体，字面窄约 16%；
#   * 中文：Songti 能命中，但字面也窄约 5~8%。
# 直接照抄烧录版的字号，软字幕看上去就会偏小、且因居中按 PIL 宽度算而整体偏左。
# 这里按实测比值放大 ASS 的 Fontsize，让**实际渲染出来的宽度**与烧录版对齐。
# 注意：居中用的 x 仍按烧录版字号量宽，放大后 libass 的实际宽度≈PIL 宽度，正好居中对齐。
# 描边（Outline）保持原值：实测 libass 的描边不随字号缩放，绝对值与烧录版一致。
ASS_EN_SIZE_BOOST = 1.20    # 40 -> 48（实测比值 0.84，1/0.84 ≈ 1.19）
ASS_CN_SIZE_BOOST = 1.0625  # 32 -> 34（实测比值 0.94，1/0.94 ≈ 1.06）


def en_size(w: int) -> int:
    return max(24, round(w * EN_SIZE_RATIO))


def cn_size(w: int) -> int:
    return max(20, round(w * CN_SIZE_RATIO))


def ass_en_size(w: int) -> int:
    """写进 ASS 的英文字号（已含播放器侧补偿）。"""
    return round(en_size(w) * ASS_EN_SIZE_BOOST)


def en_max_width(w: int) -> int:
    """英文行允许的最大像素宽度（左右各留一点边距，免得贴边）。"""
    return round(w * EN_MAX_WIDTH_RATIO)


def fit_en_size(text: str, w: int, measure) -> int:
    """这行英文实际该用的字号：不超宽 → 基准字号；超宽 → 等比缩小（下限 EN_MIN_SIZE_RATIO）。

    `measure(text, size) -> 像素宽度` 由调用方给（烧录版用 PIL 量、软字幕版同一套量法），
    但**阈值与缩字策略只在本文件**，两条产物不会漂移。
    返回基准字号时，渲染结果与"没有这个功能"逐像素一致。
    """
    base = en_size(w)
    limit = en_max_width(w)
    floor = max(1, round(base * EN_MIN_SIZE_RATIO))
    size = base
    for _ in range(8):
        if measure(text, size) <= limit:
            return size
        nxt = max(floor, min(size - 1, int(size * limit / measure(text, size))))
        if nxt >= size:
            nxt = size - 1
        size = nxt
        if size <= floor:
            return floor
    return size


def ass_cn_size(w: int) -> int:
    """写进 ASS 的中文字号（已含播放器侧补偿）。"""
    return round(cn_size(w) * ASS_CN_SIZE_BOOST)


def en_stroke(w: int) -> int:
    return max(1, round(w * EN_STROKE_RATIO))


def cn_stroke(w: int) -> int:
    return max(1, round(w * CN_STROKE_RATIO))


def base_y(h: int) -> int:
    return h - round(h * BASE_Y_RATIO)


def cn_y(h: int) -> int:
    return base_y(h) + round(h * CN_GAP_RATIO)