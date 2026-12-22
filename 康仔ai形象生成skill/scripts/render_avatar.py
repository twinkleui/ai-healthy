#!/usr/bin/env python3
"""Render the base Kangzai and an optional accessory as a transparent PNG."""

import argparse
import re
from pathlib import Path

from PIL import Image, ImageChops

ASSETS = Path(__file__).resolve().parents[1] / "assets"
LAYERS = {
    "眼镜": "glasses",
    "针织帽": "hat",
    "鸭舌帽": "cap",
    "蝴蝶结": "bow",
    "围巾": "scarf",
    "上衣": "shirt",
}


def load_layer(name):
    with Image.open(ASSETS / f"{name}.png") as layer:
        return layer.convert("RGBA")


def colorize(layer, color, item):
    shading, _, _, alpha = layer.split()
    rgb = [19 + 0.84 * int(color[start:start + 2], 16) for start in (1, 3, 5)]
    channels = []
    for tint in rgb:
        # Reuse the studio's highlights and contact shadows from its light maps.
        def lit_value(value):
            light = value / 151
            if light < 1:
                return round(tint * light)
            highlight = (light - 1) * 1.39
            return min(255, round(tint + (255 - tint) * highlight ** 1.65))

        channels.append(shading.point(lit_value))

    colored = Image.merge("RGBA", (*channels, alpha))
    if item == "眼镜":
        # The translucent highlight belongs to the lenses.
        glow = shading.point(lambda value: 255 if value > 209 else 0)
        translucent = alpha.point(lambda value: 255 if value < 222 else 0)
        mask = ImageChops.multiply(glow, translucent)
        white = Image.new("RGBA", layer.size, "white")
        white.putalpha(alpha)
        colored = Image.composite(white, colored, mask)
    return colored


def render(item=None, color=None):
    # Use the original studio registration at double resolution.
    canvas = Image.new("RGBA", (1156, 1156))
    anchor = (174, 108)
    base = load_layer("base").resize((812, 982), Image.Resampling.LANCZOS)
    canvas.alpha_composite(base, anchor)
    if item:
        accessory = colorize(load_layer(LAYERS[item]), color, item)
        canvas.alpha_composite(accessory, (64, -2))
        if item == "上衣":
            collar = load_layer("collar").resize(base.size, Image.Resampling.LANCZOS)
            canvas.alpha_composite(collar, anchor)
    return canvas.resize((1024, 1024), Image.Resampling.LANCZOS)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--item", choices=LAYERS)
    parser.add_argument("--color", help="Accessory color as #RRGGBB.")
    args = parser.parse_args()
    if args.item and not re.fullmatch(r"#[0-9a-fA-F]{6}", args.color or ""):
        parser.error("定制配饰需要 --color '#RRGGBB'")
    if args.color and not args.item:
        parser.error("指定颜色时请同时指定 --item")
    try:
        render(args.item, args.color).save(args.output, format="PNG")
    except OSError as error:
        parser.exit(1, f"无法保存康仔形象：{error}\n")


if __name__ == "__main__":
    main()
