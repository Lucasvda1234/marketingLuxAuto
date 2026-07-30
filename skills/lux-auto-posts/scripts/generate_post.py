#!/usr/bin/env python3
"""
Gerador local de post da Lux Auto (fallback quando o Canva nao esta conectado).

Uso:
    python3 generate_post.py --config config.json --out post.png

Formato do config.json:
    {
      "headline": ["LINHA 1", "LINHA 2", "LINHA 3"],
      "subtext":  ["Primeira linha de apoio.", "Segunda linha (opcional)."],
      "tag":      "TESTE O LUX AUTO GRATIS",
      "background": "white"   // "white" | "black" | "dark" (opcional, default white)
    }

Identidade (nao mudar sem o usuario pedir): fundo branco #FFFFFF / preto #141416
/ cinza escuro #1E1E22; titulo #141416 em fundo claro e #FFFFFF em fundo escuro;
destaque amarelo #FFBA00; texto secundario #6E6E74 (claro) / #A6A6AD (escuro).
A LOGO REAL (assets/logoIco.png) e composta no topo — nunca desenhar logo a mao.
"""
import argparse
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W = H = 1080
ACCENT = (255, 186, 0)  # #FFBA00

PALETTES = {
    "white": {"bg": (255, 255, 255), "title": (20, 20, 22), "sub": (110, 110, 116)},
    "black": {"bg": (20, 20, 22), "title": (255, 255, 255), "sub": (166, 166, 173)},
    "dark":  {"bg": (30, 30, 34), "title": (255, 255, 255), "sub": (166, 166, 173)},
}

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.normpath(os.path.join(HERE, "..", "assets"))
LOGO_PATH = os.path.join(ASSETS, "logoIco.png")

# Fontes: tenta Poppins (google-fonts), cai para DejaVuSans, e por fim default.
FONT_CANDIDATES = {
    "bold": [
        "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
    ],
    "regular": [
        "/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ],
}


def load_font(kind, size):
    for path in FONT_CANDIDATES[kind]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True, help="caminho do config.json")
    ap.add_argument("--out", default="post.png", help="caminho do PNG de saida")
    args = ap.parse_args()

    with open(args.config, encoding="utf-8") as fh:
        cfg = json.load(fh)

    headline = cfg.get("headline") or []
    if isinstance(headline, str):
        headline = [headline]
    subtext = cfg.get("subtext") or []
    if isinstance(subtext, str):
        subtext = [subtext]
    tag = cfg.get("tag", "")
    pal = PALETTES.get(cfg.get("background", "white"), PALETTES["white"])

    img = Image.new("RGB", (W, H), pal["bg"])
    d = ImageDraw.Draw(img)

    def text_w(text, font):
        b = d.textbbox((0, 0), text, font=font)
        return b[2] - b[0]

    def centered(text, y, font, fill):
        d.text(((W - text_w(text, font)) / 2, y), text, font=font, fill=fill)

    # --- Logo real (icone) + wordmark, centralizados no topo ---
    wordmark_font = load_font("bold", 34)
    wordmark = "LUX AUTO"
    ww = text_w(wordmark, wordmark_font)
    logo_size, gap = 52, 14
    try:
        logo = Image.open(LOGO_PATH).convert("RGBA")
        logo.thumbnail((logo_size, logo_size))
        total = logo.width + gap + ww
        x0 = int((W - total) / 2)
        logo_y = 70
        img.paste(logo, (x0, logo_y), logo)
        d.text((x0 + logo.width + gap, logo_y + (logo.height - 34) / 2),
               wordmark, font=wordmark_font, fill=pal["title"])
    except FileNotFoundError:
        # sem a logo real, so o wordmark (nunca desenhar logo falsa)
        centered(wordmark, 80, wordmark_font, pal["title"])

    # --- Headline (auto-ajuste de tamanho) ---
    size = 78
    hfont = load_font("bold", size)
    while headline and max(text_w(l, hfont) for l in headline) > W - 140 and size > 40:
        size -= 4
        hfont = load_font("bold", size)
    line_h = int(size * 1.2)
    start_y = 300
    for i, line in enumerate(headline):
        centered(line, start_y + i * line_h, hfont, pal["title"])

    # linha amarela sob o titulo
    uy = start_y + len(headline) * line_h + 16
    bar_w = 170
    d.rectangle([(W - bar_w) / 2, uy, (W + bar_w) / 2, uy + 10], fill=ACCENT)

    # --- Subtexto ---
    sfont = load_font("regular", 30)
    sy = uy + 55
    for i, line in enumerate(subtext):
        centered(line, sy + i * 42, sfont, pal["sub"])

    # --- Barra amarela inferior com o CTA/tag ---
    if tag:
        bar_h = 150
        d.rectangle([0, H - bar_h, W, H], fill=ACCENT)
        tfont = load_font("bold", 42)
        d.text(((W - text_w(tag, tfont)) / 2, H - bar_h / 2 - 24),
               tag, font=tfont, fill=(20, 20, 22))

    img.save(args.out)
    print(f"saved: {args.out}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # noqa: BLE001
        print(f"erro ao gerar post: {exc}", file=sys.stderr)
        sys.exit(1)
