# What can you read from two frames?

[Spooky Shift](README.md) · **Sample log** · [Jump to the readings](#first-readings)

A tool-assisted language model read the PNGs from **20 fresh clips**. It could transcribe or name a subject consistent with the filename in **19**. One picture showed little more than a strip along the bottom.

The program only writes an image and reports a shift. A reader still has to decide what the image shows. If you want to try that yourself, keep the readings folded until you have written down your answers.

## Repeat the check

Start in the repository root with [the decoder dependencies](README.md#try-it-on-a-video) installed. Use Bash. Each **shard** is a file holding part of the dataset and takes hundreds of megabytes to download. Pick one of `0`, `2`, `4` or `6`. The example starts with zero.

Use a fresh working directory for each attempt. The download replaces the named Parquet file, and [sample.py](sample.py) requires a directory that does not yet exist. If extraction stops partway through, use a new destination.

```bash
python -m pip install pyarrow
i=0
rev=f81d4d299b691ca02e706130c15398707c37d426
base=https://huggingface.co/datasets/timeblindness/spooky-bench/resolve
curl -fL "$base/$rev/data/train-0000$i-of-00007.parquet" -o "$i.parquet"
python sample.py "$i.parquet" "batch$i"
```

Look for six numbered files and `key.tsv` in the batch directory. The numbers are zero-based row positions within the shard. **Leave the key closed.** It contains the original paths, which often spell out the answer.

```bash
for video in batch"$i"/*.mp4; do
    python decode.py "$video" "$video.png"
done
```

Read each PNG in numerical order. Write the exact words for text, the category for a shape or object, or the subject you can identify in a scene. Record an unreadable result as *unresolved* before trying another pair. Then check your notes.

```bash
cat "batch$i/key.tsv"
```

## First readings

| Material | Agreement with filename | What counted |
| --- | ---: | --- |
| Text | 9 of 9 | Same words |
| Objects | 5 of 5 | Same kind of object |
| Shapes | 3 of 3 | Same shape, regardless of orientation |
| Scenes | 2 of 3 | Recognisable subject, no action required |

<details>
<summary><b>Open the answer sheet</b> · All 20 readings and the filename cues</summary>

| Shard | Row | First reading | Filename cue |
| --- | --- | --- | --- |
| 0 | 11 | helium | helium |
| 0 | 20 | coffee shop musings | coffee shop musings |
| 0 | 31 | artificial minds think | artificial minds think |
| 0 | 42 | morning mist rises | morning mist rises |
| 0 | 53 | space debris orbits | space debris orbits |
| 0 | 61 | midnight jazz | midnight jazz |
| 2 | 11 | quantum fields fluctuate | quantum fields fluctuate |
| 2 | 20 | fresh baked bread | fresh baked bread |
| 2 | 31 | cosmic dust settles | cosmic dust settles |
| 2 | 42 | seated baby | baby |
| 2 | 53 | ladder | ladder |
| 2 | 61 | hammer | hammer |
| 4 | 11 | octopus | octopus |
| 4 | 20 | fish | fish |
| 4 | 31 | down arrow | arrow |
| 4 | 42 | rectangle | rectangle |
| 4 | 53 | left pointing heart | heart |
| 6 | 31 | bicycle | bicycle |
| 6 | 42 | unresolved | human_8_bicycle |
| 6 | 53 | person | man_1 |

</details>

### Which rows count?

The first run used the same six positions in each of four shards. Four of those 24 rows fall outside the comparison.

- **Shard 4, row 61** contained a raw depth map. Seeing it could have helped the reader recognise a related scene in shard 6, row 53.
- **Shard 6, rows 11 and 20** contained WebP stills. The loop skips them.
- **Shard 6, row 61** matched a public demonstration video byte for byte. The reader had already seen it.

## The second look

<details>
<summary><b>Inspect the miss</b> · Reveals the subject of shard 6, row 42</summary>

![First pair showing a horizontal strip, then a later pair showing a cyclist near the centre.](figures/cyclist.png)

**Frames 0–1 and 873–874** · Both runs reported `(0, 0)`. Look just above the strip in the right panel.

After seeing the filename, the reader checked a pair halfway through the clip. A cyclist appeared. A zero shift means ordinary subtraction won the search. It tells you nothing about whether the subject is in view.

With shard 6 extracted, compare the new image against `batch6/42.mp4.png`.

```bash
python decode.py batch6/42.mp4 cyclist.png --start 873
```

The second look stays outside the first count. To test whether sampling several pairs helps, choose the positions before opening any keys and use the same rule for every clip.

</details>

## What the count means

These were fixed rows from [SpookyBench](https://huggingface.co/datasets/timeblindness/spooky-bench/tree/f81d4d299b691ca02e706130c15398707c37d426). The reader recorded each batch before consulting its key. Filenames offer rough checks. They cannot establish every detail of an interpretation, and recognising a person says little about understanding an action.

The [original study](https://arxiv.org/abs/2505.24867) asks what video models can perceive. Here the reader saw a picture computed from motion. This small exercise gives no benchmark-wide accuracy estimate and cannot rank models or show that a model has learned to decode the video unaided.

The original run used the dataset's main branch at the revision pinned above, FFmpeg 7.1.6, NumPy 2.3.5, Pillow 13.0.0 and PyArrow 25.0.1.

[Back to the experiment](#repeat-the-check) · [How alignment works](README.md#what-went-dark) · [Command reference](README.md#command-reference)
