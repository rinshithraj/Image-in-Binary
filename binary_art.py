#!/usr/bin/env python3
"""Show any image in the terminal using only 0s and 1s."""
import argparse
import os
import shutil
import sys

from PIL import Image, ImageEnhance, ImageOps


def render(path, width, mode, contrast):
    img = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    img = ImageEnhance.Contrast(img).enhance(contrast)

    # Terminal characters are about twice as tall as they are wide
    height = max(1, round(img.height / img.width * width * 0.5))
    img = img.resize((width, height), Image.LANCZOS)

    if mode == "mono":
        # Dithering: 1 = light pixel (bold), 0 = dark pixel (dim)
        bits = img.convert("1")
        for y in range(height):
            yield "".join(
                "\033[1;97m1" if bits.getpixel((x, y)) else "\033[0;90m0"
                for x in range(width)
            ) + "\033[0m"
    else:
        # Truecolor: each digit takes the pixel's color
        gray = img.convert("L")
        for y in range(height):
            line = []
            for x in range(width):
                r, g, b = img.getpixel((x, y))
                bit = "1" if gray.getpixel((x, y)) > 127 else "0"
                # A darker background of the same color makes the picture clearer
                line.append(
                    f"\033[48;2;{r//2};{g//2};{b//2}m\033[38;2;{r};{g};{b}m{bit}"
                )
            yield "".join(line) + "\033[0m"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("image", help="path to the image file")
    p.add_argument("-w", "--width", type=int, help="characters per line")
    p.add_argument("-m", "--mode", choices=["color", "mono"], default="color")
    p.add_argument("-c", "--contrast", type=float, default=1.2)
    a = p.parse_args()

    if os.name == "nt":
        os.system("")  # turns on ANSI colors in Windows terminals

    width = a.width or shutil.get_terminal_size((100, 30)).columns - 1
    if width < 1:
        sys.exit("Width must be at least 1")

    try:
        for line in render(a.image, width, a.mode, a.contrast):
            print(line)
    except OSError as e:
        sys.exit(f"Could not open image: {e}")


if __name__ == "__main__":
    main()