# Spooky Shift

**How far do you have to move one frame of static before you can read it?**

![Three differences from the same two frames. At zero pixels there is static. At one pixel the words electronic pulse emerge. At two they stand out against black.](figures/pulse.png)

**No shift · One pixel right · Two pixels right**<br>
Watch the space *between* the letters. By the middle panel you can read the message. The last pixel clears the background.

Spooky Shift finds that displacement for you. Give it a video of moving noise and it writes a PNG showing what changed after alignment. You supply the eyes. A CPU is enough.

[Try the clip](#try-it-on-a-video) · [Read the picture](#what-went-dark) · [Look up an option](#command-reference) · [Repeat the experiment](RESULTS.md)

## Try it on a video

Use Bash from the repository root with Python 3.10 or later in an active virtual environment. For video, put `ffmpeg` and `ffprobe` on your PATH. The download uses `curl` and replaces `run/demo.mp4` if it exists. If you only want to understand the trick, skip to [the ring](#what-went-dark).

```bash
python -m pip install -r requirements.txt
mkdir -p run
curl -fL https://timeblindness.github.io/assets/words/1b3df5a029af.mp4 -o run/demo.mp4
python decode.py run/demo.mp4 run/reveal.png
```

You should see this line.

```text
Frame 2 shift (x, y) = (2, 0) px
```

Open **run/reveal.png**. Look for *electronic pulse* on two lines. The terminal tells you how to move the second frame **back into alignment**. Here the background travelled left.

> [!TIP]
> Use a fresh output name for every run. The decoder protects existing pictures.

### Make the other two panels

The **radius** is the furthest the program may search in pixels. Zero forces plain subtraction. One lets the program try a single step in any of four directions.

```bash
python decode.py run/demo.mp4 run/plain.png --radius 0
python decode.py run/demo.mp4 run/one.png --radius 1
```

Open the two PNGs side by side. The reported shifts should be `(0, 0)` and `(1, 0)`. **Your turn.** Give the search one more pixel than the background travelled. Will it use it? Predict the terminal output, then check.

```bash
python decode.py run/demo.mp4 run/three.png --radius 3
cmp run/reveal.png run/three.png
```

If `cmp` prints nothing, both searches produced identical files. The [scoring rule](#command-reference) explains why a wider search can pick the same shift.

## What went dark?

![A synthetic noise frame, the difference without alignment and a bright ring after alignment.](example.png)

**A controlled experiment** · One frame, plain subtraction, then a four-pixel correction. The [generator](example.py) sends the speckles inside the ring right and the rest left.

A white speck turns up four pixels to the left of its old position. Slide the second frame right by four and the speck lands on itself. White minus white gives zero. Black minus black does too. An entire field of busy static goes black.

Inside the ring the speckles travelled the other way. The same correction puts them eight pixels away from their starting positions. Some still match by chance. Enough disagree to draw a ring. The brightness left after subtraction is called the **residual**.

So how does the program know which part is the background? It doesn't. It picks the shift that leaves the smallest average difference across the picture. In this example most of the picture lies outside the ring. If almost everything moved together, the very thing you wanted to see could disappear.

<details>
<summary><b>Recreate the ring offline</b> · Python and the installed dependencies are enough</summary>

Run from the repository root. The generator writes to the current directory. Give it an empty one because this checkout already contains `example.png`.

```bash
mkdir -p run/ring
(cd run/ring && python ../../example.py)
cmp example.png run/ring/example.png
```

Expect `(4, 0)`. Silence from `cmp` means the files match byte for byte. If PNG encoders differ, compare the images visually. The generator smooths all three panels with a one-pixel blur for display.

</details>

## Command reference

```text
usage: decode.py [-h] [--radius RADIUS] [--start START] video output
```

| Argument | What it controls |
| --- | --- |
| `video` | Local file. FFmpeg reads the first video stream in grayscale at stored size, ignoring rotation metadata. |
| `output` | New file in an existing directory. Contents are PNG regardless of extension. |
| `--start` | First frame index, default **0**. Use a nonnegative integer. FFmpeg decodes through earlier frames. |
| `--radius` | Maximum whole-pixel shift, default **16**. Use zero or more, strictly below half the shorter image dimension. |
| `-h`, `--help` | Print usage and exit. |

**Frame 2** in the output always means the second frame of your pair. For `--start 100` that's frame 101. Positive x means right and positive y means down.

<details>
<summary><b>How the 65 default candidates are scored</b></summary>

[decode.py](decode.py) tries zero, then right, left, down and up at each distance from 1 to 16. It never combines axes. It excludes a border as wide as the search radius and samples every fourth row and column. All candidates in one run use the same pixels from the first frame. Changing the radius also changes that grid.

The score is the mean absolute difference between sampled gray levels. The first minimum wins ties. Signed subtraction keeps a change from 0 to 255 as large as the reverse change. The decoder computes the winning difference at full resolution, zeros the non-overlapping edges and returns the shift and unsmoothed image. The command line applies a two-pixel Gaussian blur before saving.

One shift keeps the search small. Diagonal travel, several competing motions and unrelated noise can all leave a busy picture. Even random noise has a lowest score.

Run `python -m unittest` to check both axes, signs, borders, unsigned underflow and invalid dimensions in [the synthetic tests](test_decode.py).

</details>

## When the picture looks wrong

**Still static?** Compare with `--radius 0`. If the winning shift hits the search limit, try `--radius 32` on a large enough image. If the result stays busy, inspect a different pair.

**All black?** Identical frames cancel perfectly. On a clip with at least 102 frames, try `--start 100`. A shift of zero can also reveal a subject. [The scene experiment](RESULTS.md#the-second-look) shows why.

### `Need two complete frames of the same size`

Check that the input is a video and that another frame follows your starting frame. Retry at `--start 0`. A still image can open successfully and still fail this check.

### `Start frame must be nonnegative`

The first frame is zero. Negative indices cannot count back from the end.

### `Check dimensions and search radius`

At 960 × 540 the largest valid radius is 269. Try the default first. Python callers also need two equally sized grayscale arrays.

### `File exists`

Choose a new output path. For a missing file error, check the input path, output directory and both FFmpeg programs. If the problem persists, [report the command and error](https://github.com/h4rm0n1c/spooky-shift/issues/new) with the frame size, tool versions and a shareable sample.

---

Harrison McLean proposed comparing adjacent frames after seeing [Time Blindness](https://timeblindness.github.io/), the source of the opening clip. Ujjwal Upadhyay, Mukul Ranjan, Zhiqiang Shen and Mohamed Elhoseiny created [SpookyBench](https://huggingface.co/datasets/timeblindness/spooky-bench) to study [video-language models](https://arxiv.org/abs/2505.24867). Our [independent sample log](RESULTS.md) records what a model could read after this preprocessing step.

[Back to the first pair](#spooky-shift) · [Decoder](decode.py) · [Sample log](RESULTS.md)
