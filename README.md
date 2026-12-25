# Image-in-Binary
Turn any image into art made entirely of **0s and 1s**, rendered directly in your terminal.

Each pixel becomes a binary digit. Bright pixels become `1`, dark pixels become `0`, and in color mode every digit takes on the color of the pixel it replaces.

## Features

- Truecolor mode, where each digit keeps the pixel's color
- Mono mode, a dithered black-and-white look with bold `1`s and dim `0`s
- Auto-fits to your terminal width, or set your own
- Adjustable contrast
- Corrects the aspect ratio for tall terminal characters
- Works on Windows, macOS and Linux

## Installation

```bash
git clone https://github.com/<your-username>/binary-art.git
cd binary-art
pip install pillow
```

## Usage

```bash
python3 binary_art.py image.jpg
```

| Option | Description | Default |
|---|---|---|
| `-w`, `--width` | Characters per line | terminal width |
| `-m`, `--mode` | `color` or `mono` | `color` |
| `-c`, `--contrast` | Contrast multiplier | `1.2` |

**Examples**

```bash
python3 binary_art.py photo.png -w 200
python3 binary_art.py photo.png -m mono -c 1.5
```

## Tips

- Zoom your terminal out (Ctrl and minus) and use a larger `--width` for more detail.
- Color mode needs a truecolor terminal, such as Windows Terminal, iTerm2, GNOME Terminal or Kitty.
- Tall images will scroll, so lower the width to fit them on one screen.

## How it works

1. The image is resized to the target width, with the height halved to match terminal character proportions.
2. The brightness of each pixel is compared with a threshold to choose `0` or `1`.
3. ANSI escape codes color each digit.
