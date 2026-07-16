#!/usr/bin/env python3
"""One-off script to generate placeholder PNG assets (app icons + sample
workout thumbnails) with zero external dependencies. Safe to delete after
you swap in your own real images/icons."""
import struct
import zlib
import os

BASE = os.path.dirname(os.path.abspath(__file__))


def write_png(path, width, height, pixel_func):
    raw = bytearray()
    for y in range(height):
        raw.append(0)  # filter type: none
        for x in range(width):
            r, g, b, a = pixel_func(x, y)
            raw += bytes((r, g, b, a))
    compressed = zlib.compress(bytes(raw), 9)

    def chunk(tag, data):
        c = tag + data
        return struct.pack('>I', len(data)) + c + struct.pack('>I', zlib.crc32(c) & 0xffffffff)

    sig = b'\x89PNG\r\n\x1a\n'
    ihdr = struct.pack('>IIBBBBB', width, height, 8, 6, 0, 0, 0)  # RGBA
    with open(path, 'wb') as f:
        f.write(sig)
        f.write(chunk(b'IHDR', ihdr))
        f.write(chunk(b'IDAT', compressed))
        f.write(chunk(b'IEND', b''))


def lerp(a, b, t):
    return int(a + (b - a) * t)


def make_icon(path, size, bg=(79, 70, 229)):
    cx, cy = size / 2, size / 2
    bar_half_w = size * 0.27
    bar_thick = size * 0.10
    weight_r = size * 0.165

    def pixel(x, y):
        px, py = x + 0.5, y + 0.5
        on_bar = abs(py - cy) <= bar_thick / 2 and abs(px - cx) <= bar_half_w
        left_c = (px - (cx - bar_half_w)) ** 2 + (py - cy) ** 2 <= weight_r ** 2
        right_c = (px - (cx + bar_half_w)) ** 2 + (py - cy) ** 2 <= weight_r ** 2
        if on_bar or left_c or right_c:
            return (255, 255, 255, 255)
        return (bg[0], bg[1], bg[2], 255)

    write_png(path, size, size, pixel)


def make_thumbnail(path, width, height, color_top, color_bottom):
    def pixel(x, y):
        t = y / max(height - 1, 1)
        r = lerp(color_top[0], color_bottom[0], t)
        g = lerp(color_top[1], color_bottom[1], t)
        b = lerp(color_top[2], color_bottom[2], t)
        return (r, g, b, 255)

    write_png(path, width, height, pixel)


if __name__ == '__main__':
    icons_dir = os.path.join(BASE, 'icons')
    images_dir = os.path.join(BASE, 'images')

    make_icon(os.path.join(icons_dir, 'icon-192.png'), 192)
    make_icon(os.path.join(icons_dir, 'icon-512.png'), 512)
    make_icon(os.path.join(icons_dir, 'apple-touch-icon.png'), 180)

    make_thumbnail(os.path.join(images_dir, 'placeholder-legs.png'), 480, 360, (251, 146, 60), (194, 65, 12))
    make_thumbnail(os.path.join(images_dir, 'placeholder-cardio.png'), 480, 360, (248, 113, 113), (185, 28, 28))
    make_thumbnail(os.path.join(images_dir, 'placeholder-arms.png'), 480, 360, (96, 165, 250), (29, 78, 216))

    print('Generated icons and placeholder thumbnails.')
