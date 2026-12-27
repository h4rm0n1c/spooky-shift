"""Reveal motion in two adjacent frames of a noise video."""
import argparse
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image, ImageFilter


def read_pair(path, start=0):
    if start < 0:
        raise ValueError('Start frame must be nonnegative')
    source = str(Path(path).resolve())
    size = subprocess.check_output([
        'ffprobe', '-v', 'error', '-select_streams', 'v:0',
        '-show_entries', 'stream=width,height', '-of', 'csv=p=0', source
    ])
    w, h = map(int, size.strip().split(b',')[:2])
    raw = subprocess.check_output([
        'ffmpeg', '-v', 'error', '-noautorotate', '-i', source,
        '-map', '0:v:0', '-vf', f'trim=start_frame={start}', '-frames:v', '2', '-vsync', '0',
        '-pix_fmt', 'gray', '-f', 'rawvideo', '-'
    ])
    if len(raw) != 2*w*h:
        raise ValueError('Need two complete frames of the same size')
    return np.frombuffer(raw, dtype=np.uint8).reshape(2, h, w)


def decode(a, b, radius=16):
    """Return the shift applied to b (x, y) and the absolute residual."""
    h, w = a.shape
    if b.shape != a.shape or min(h, w) <= 2*radius or radius < 0:
        raise ValueError('Check dimensions and search radius')
    # Score each candidate on identical interior pixels. Keep native resolution.
    a, b = a.astype(np.int16), b.astype(np.int16)
    r = radius
    core = a[r:h-r:4, r:w-r:4]

    def cost(shift):
        x, y = shift
        patch = b[r-y:h-r-y:4, r-x:w-r-x:4]
        return np.abs(core - patch).mean()

    shifts = [(0, 0)]
    for d in range(1, r+1):
        shifts.extend([(d, 0), (-d, 0), (0, d), (0, -d)])
    x, y = min(shifts, key=cost)
    diff = np.abs(a - np.roll(b, (y, x), axis=(0, 1)))
    # Discard wrapped pixels.
    diff[:max(y, 0)] = 0
    diff[h+min(y, 0):] = 0
    diff[:, :max(x, 0)] = 0
    diff[:, w+min(x, 0):] = 0
    return (x, y), Image.fromarray(diff.astype(np.uint8))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('video')
    parser.add_argument('output', type=Path)
    parser.add_argument('--radius', type=int, default=16)
    parser.add_argument('--start', type=int, default=0)
    args = parser.parse_args()
    try:
        shift, image = decode(*read_pair(args.video, args.start), radius=args.radius)
        with args.output.open('xb') as out:
            image.filter(ImageFilter.GaussianBlur(2)).save(out, format='PNG')
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
    print(f'Frame 2 shift (x, y) = {shift} px')


if __name__ == '__main__':
    main()
