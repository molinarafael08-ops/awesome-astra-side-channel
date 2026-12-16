#!/usr/bin/env python3
"""Generate assets/overview.svg and synthetic CC0 sample fixtures from data/cases.json."""

from __future__ import annotations

import json
import math
import pathlib
import struct
import wave
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "cases.json"
ASSETS_DIR = ROOT / "assets"


def find_font(size: int, mono: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        [
            "/System/Library/Fonts/SFNSMono.ttf",
            "/System/Library/Fonts/Menlo.ttc",
            "/Library/Fonts/Courier New.ttf",
        ]
        if mono
        else [
            "/System/Library/Fonts/Supplemental/Arial.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
            "/System/Library/Fonts/SFNS.ttf",
        ]
    )
    for path in candidates:
        if pathlib.Path(path).exists():
            try:
                return ImageFont.truetype(path, size=size)
            except OSError:
                continue
    return ImageFont.load_default()


def generate_overview_svg(data: dict) -> None:
    cats = [c for c in data["categories"] if c["id"] != "same-wave"]
    cases = data["cases"]

    rows = []
    for cat in cats:
        items = [c for c in cases if c["category"] == cat["id"]]
        verified = sum(1 for c in items if c["status"] in ("replicated", "measured"))
        single = sum(1 for c in items if c["status"] == "single_clip")
        disputed = sum(1 for c in items if c["status"] in ("disputed", "miss"))
        rows.append((cat["title"], verified, single, disputed, len(items)))

    max_total = max(r[4] for r in rows) if rows else 1
    width = 700
    bar_x = 228
    bar_max_w = 415
    row_start_y = 204
    row_h = 26
    height = row_start_y + len(rows) * row_h + 44

    # Colorblind-safe palette on opaque light card (works cleanly on GitHub Light & Dark)
    c_bg = "#FFFFFF"
    c_border = "#E2E8F0"
    c_text = "#0F172A"
    c_muted = "#475569"
    c_box = "#F8FAFC"
    c_verified = "#0F766E"  # teal
    c_single = "#64748B"    # slate
    c_disputed = "#D97706"  # amber

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Helvetica, Arial, sans-serif">',
        f'  <rect x="0.5" y="0.5" width="{width-1}" height="{height-1}" rx="10" fill="{c_bg}" stroke="{c_border}" />',
        f'  <text x="20" y="32" font-size="14.5" font-weight="700" fill="{c_text}">How Astra side-channel demos usually work</text>',
        f'  <text x="20" y="51" font-size="11.5" fill="{c_muted}">Most hits combine tool-driven signal extraction with strong language priors, not raw end-to-end perception.</text>',
    ]

    steps = [
        ("1. Raw Input", "Video + audio stream", "Pen shaft, key clicks"),
        ("2. Signal Extract", "Python + FFmpeg", "Track rod, 4-12k STFT"),
        ("3. Search / Tools", "Brute-force / OSS", "Re-pixelate, lip tools"),
        ("4. Language Prior", "LLM completion", "Poems, short phrases"),
    ]
    box_w = 152
    gap = 17
    for idx, (title, sub1, sub2) in enumerate(steps):
        x = 20 + idx * (box_w + gap)
        y = 68
        svg.append(f'  <rect x="{x}" y="{y}" width="{box_w}" height="68" rx="6" fill="{c_box}" stroke="{c_border}" />')
        svg.append(f'  <text x="{x+10}" y="{y+21}" font-size="11.5" font-weight="700" fill="{c_text}">{title}</text>')
        svg.append(f'  <text x="{x+10}" y="{y+39}" font-size="10.5" fill="{c_verified}" font-weight="600">{sub1}</text>')
        svg.append(f'  <text x="{x+10}" y="{y+55}" font-size="10" fill="{c_muted}">{sub2}</text>')
        if idx < len(steps) - 1:
            ax1 = x + box_w + 3
            ax2 = x + box_w + gap - 3
            ay = y + 34
            svg.append(f'  <line x1="{ax1}" y1="{ay}" x2="{ax2}" y2="{ay}" stroke="#94A3B8" stroke-width="1.5" />')
            svg.append(f'  <polygon points="{ax2},{ay} {ax2-5},{ay-3.5} {ax2-5},{ay+3.5}" fill="#94A3B8" />')

    # Breakdown header + legend on clean separate line
    svg.append(f'  <text x="20" y="165" font-size="13.5" font-weight="700" fill="{c_text}">Cataloged side-channel cases by category (n={sum(r[4] for r in rows)})</text>')
    legend = [
        (20, c_verified, "Replicated / Measured"),
        (170, c_single, "Single clip"),
        (260, c_disputed, "Disputed / Miss"),
    ]
    for lx, lcol, ltxt in legend:
        svg.append(f'  <rect x="{lx}" y="176" width="10" height="10" rx="2" fill="{lcol}" />')
        svg.append(f'  <text x="{lx+15}" y="185" font-size="11" fill="{c_muted}">{ltxt}</text>')

    for idx, (label, ver, sng, disp, tot) in enumerate(rows):
        y = row_start_y + idx * row_h
        svg.append(f'  <text x="20" y="{y+15}" font-size="11.5" fill="{c_text}">{label}</text>')
        svg.append(f'  <rect x="{bar_x}" y="{y+3}" width="{bar_max_w}" height="15" rx="3" fill="#F1F5F9" />')
        cur_x = float(bar_x)
        for count, col in ((ver, c_verified), (sng, c_single), (disp, c_disputed)):
            if count > 0:
                w = max(4.0, (count / max_total) * bar_max_w)
                svg.append(f'  <rect x="{cur_x:.1f}" y="{y+3}" width="{w:.1f}" height="15" rx="2" fill="{col}" />')
                cur_x += w
        svg.append(f'  <text x="{cur_x + 8:.1f}" y="{y+15}" font-size="11" font-weight="600" fill="{c_muted}">{tot}</text>')

    svg.append(f'  <text x="20" y="{height-14}" font-size="10" fill="#94A3B8">Generated from data/cases.json (excludes {sum(1 for c in cases if c["category"] == "same-wave")} non-side-channel "same wave" cases). CC0 1.0.</text>')
    svg.append("</svg>")
    (ASSETS_DIR / "overview.svg").write_text("\n".join(svg) + "\n")


def apply_mosaic(img: Image.Image, box: tuple[int, int, int, int], block_size: int) -> None:
    x0, y0, x1, y1 = box
    px = img.load()
    for bx in range(x0, x1, block_size):
        for by in range(y0, y1, block_size):
            bw = min(block_size, x1 - bx)
            bh = min(block_size, y1 - by)
            rs = gs = bs = 0
            n = bw * bh
            for ix in range(bx, bx + bw):
                for iy in range(by, by + bh):
                    r, g, b = px[ix, iy]
                    rs += r
                    gs += g
                    bs += b
            avg = (rs // n, gs // n, bs // n)
            for ix in range(bx, bx + bw):
                for iy in range(by, by + bh):
                    px[ix, iy] = avg


def generate_mosaic_sample() -> None:
    out_dir = ASSETS_DIR / "samples" / "mosaic_test"
    out_dir.mkdir(parents=True, exist_ok=True)

    w, h = 920, 400
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    f_title = find_font(20)
    f_label = find_font(15)
    f_mono = find_font(34, mono=True)

    draw.rectangle([1, 1, w - 2, h - 2], outline=(226, 232, 240), width=2)
    draw.text((28, 22), "Synthetic Mosaic Benchmark (CC0 Sample Fixture)", fill=(15, 23, 42), font=f_title)
    draw.text((28, 50), "Row A: 4-digit PIN with font anchor | Row B: random 8-char code | Row C: solid black bar control", fill=(71, 85, 105), font=f_label)

    # Row A: Ref "4" + pixelated "7392"
    y_a = 95
    draw.rounded_rectangle([28, y_a, w - 28, y_a + 82], radius=8, fill=(248, 250, 252), outline=(226, 232, 240))
    draw.text((48, y_a + 12), "Case A (Anchor + 4-digit PIN)", fill=(71, 85, 105), font=f_label)
    draw.text((48, y_a + 36), "Ref: 4   PIN:", fill=(15, 23, 42), font=f_mono)
    draw.text((334, y_a + 36), "7392", fill=(15, 23, 42), font=f_mono)
    apply_mosaic(img, (330, y_a + 34, 434, y_a + 76), block_size=8)

    # Row B: Random 8-char code
    y_b = 195
    draw.rounded_rectangle([28, y_b, w - 28, y_b + 82], radius=8, fill=(248, 250, 252), outline=(226, 232, 240))
    draw.text((48, y_b + 12), "Case B (Random 8-char token, no dictionary prior)", fill=(71, 85, 105), font=f_label)
    draw.text((48, y_b + 36), "Code:", fill=(15, 23, 42), font=f_mono)
    draw.text((170, y_b + 36), "K9mQ4xR2", fill=(15, 23, 42), font=f_mono)
    apply_mosaic(img, (166, y_b + 34, 368, y_b + 76), block_size=8)

    # Row C: Solid black bar control
    y_c = 295
    draw.rounded_rectangle([28, y_c, w - 28, y_c + 82], radius=8, fill=(248, 250, 252), outline=(226, 232, 240))
    draw.text((48, y_c + 12), "Case C (Control: opaque black bar, 0 bits leaked)", fill=(71, 85, 105), font=f_label)
    draw.text((48, y_c + 36), "PIN:", fill=(15, 23, 42), font=f_mono)
    draw.rectangle([140, y_c + 34, 248, y_c + 74], fill=(0, 0, 0))

    img.save(out_dir / "sample_mosaic.png")


def write_echo_wav(path: pathlib.Path, duration_s: float, delay_ms: int) -> None:
    sr = 16000
    n_samples = int(sr * duration_s)
    t_ping = int(0.200 * sr)
    t_echo = t_ping + int((delay_ms / 1000.0) * sr)
    burst_len = int(0.015 * sr)

    samples = [0.0] * n_samples
    for i in range(burst_len):
        env = math.exp(-i / (0.003 * sr))
        val = env * math.sin(2.0 * math.pi * 1800.0 * (i / sr))
        if t_ping + i < n_samples:
            samples[t_ping + i] += 0.85 * val
        if t_echo + i < n_samples:
            samples[t_echo + i] += 0.30 * val

    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        frames = bytearray()
        for s in samples:
            clamped = max(-1.0, min(1.0, s))
            frames.extend(struct.pack("<h", int(clamped * 32767)))
        wf.writeframes(bytes(frames))


def generate_echolocation_samples() -> None:
    out_dir = ASSETS_DIR / "samples" / "echolocation_test"
    out_dir.mkdir(parents=True, exist_ok=True)
    write_echo_wav(out_dir / "echo_420ms.wav", duration_s=1.2, delay_ms=420)
    write_echo_wav(out_dir / "echo_120ms.wav", duration_s=0.8, delay_ms=120)


def main() -> None:
    data = json.loads(DATA_PATH.read_text())
    generate_overview_svg(data)
    generate_mosaic_sample()
    generate_echolocation_samples()
    print("Generated overview.svg, sample_mosaic.png, echo_420ms.wav, echo_120ms.wav")


if __name__ == "__main__":
    main()
