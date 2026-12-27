# Spooky Shift

Recover a hidden silhouette from two frames of moving static. The trick is to move the second frame until the background lines up. Subtract the frames and the background goes dark.

![Three panels showing static, more static after subtraction, then a bright ring after alignment](example.png)

**Left to right** · One frame, ordinary subtraction, subtraction after shifting four pixels right. [Recreate the ring](example.py) with synthetic noise.

## Try it on a video

You'll need Python 3.10 or later, plus FFmpeg and ffprobe on your PATH. From the project directory in a Python environment, run the following commands.

```sh
python -m pip install -r requirements.txt
curl -fL https://timeblindness.github.io/assets/words/1b3df5a029af.mp4 -o demo.mp4
python decode.py demo.mp4 reveal.png
```

Expect `Frame 2 shift (x, y) = (2, 0) px`. Open **reveal.png** and you should see *electronic pulse*. The program produces an image. You read the words.

## Why ordinary subtraction misses the letters

Both the letters and the background move. Compare the same screen position twice and both look busy. Follow the background instead and only the letters change.

[decode.py](decode.py) reads the first two frames in grayscale at their original size. It tries zero and shifts of 1 through 16 pixels in either direction along each axis. It measures the mean absolute difference on a grid spaced four pixels apart, keeping the same interior region for every trial. The lowest score wins. Positive x moves frame two right, positive y moves it down.

The decoder subtracts at full resolution, blacks out edges with no overlap and smooths the result with a two-pixel Gaussian blur. One global shift keeps the search cheap. It can miss diagonal motion, multiple moving regions or a small foreground that travels with the background.

## If the picture looks wrong

- **Still static?** Try `python decode.py demo.mp4 plain.png --radius 0` for a direct comparison. If the winning shift hits the search limit, try `--radius 32`. The radius must be a nonnegative integer smaller than half the shorter dimension.
- **Black image?** Check whether the first two frames are duplicates. Try `--start 100` to compare frames 100 and 101 instead. Counting starts at zero (the default) and FFmpeg reads through earlier frames. The decoder always chooses a shift, even when there is no useful signal.
- **No output?** Use a fresh filename in an existing directory. The program refuses to overwrite files and needs two decodable frames.

## Evidence

See [the sample log](RESULTS.md) for the readings and their limits. Run `python -m unittest` for synthetic checks of axis, sign, border handling, subtraction and dimensions.

Harrison McLean proposed comparing adjacent frames after seeing [Time Blindness](https://timeblindness.github.io/). This independent experiment uses the [SpookyBench dataset](https://huggingface.co/datasets/timeblindness/spooky-bench) by Ujjwal Upadhyay, Mukul Ranjan, Zhiqiang Shen and Mohamed Elhoseiny. Their [paper](https://arxiv.org/abs/2505.24867) studies video models. This tool gives a reader a motion cue.
