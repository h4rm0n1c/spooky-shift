# What two frames revealed

I read the output images before opening the corresponding filename keys. All nine phrases matched. The five objects and three shapes matched at the category level. Two of three new scene clips showed a recognisable subject. The remaining clip showed a strip across the bottom.

These are visual readings by a tool-assisted language model. The decoder itself returns pixels and a shift. This small, fixed sample cannot establish benchmark accuracy or model superiority.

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

## The missed cyclist

After reading the key, I tried frames 873 and 874 of shard 6 row 42. A rider appeared near the centre. Both pairs picked zero shift. The subject's visibility changed with time. This second look stays outside the initial result.

Four of 24 rows sit outside the table. Shard 4 row 61 was a raw depth map of a person. Shard 6 rows 11 and 20 were WebP stills. Row 61 of that shard matched the public video demo byte for byte. The raw depth map could have primed recognition of the related man_1 scene.

## Repeat the check

Use Bash with the [decoder dependencies](README.md#try-it-on-a-video) installed. Each shard downloads hundreds of MB. Pick 0, 2, 4 or 6. The first run used main at the revision below. Filenames give away answers, so open the key last.

```bash
python -m pip install pyarrow
i=0
rev=f81d4d299b691ca02e706130c15398707c37d426
base=https://huggingface.co/datasets/timeblindness/spooky-bench/resolve
curl -fL "$base/$rev/data/train-0000$i-of-00007.parquet" -o "$i.parquet"
python sample.py "$i.parquet" "batch$i"
for video in batch"$i"/*.mp4; do
    python decode.py "$video" "$video.png"
done
```

Read the images in row order, write down what you see, then run `cat "batch$i/key.tsv"`. Use a fresh directory each time. For the follow-up run `python decode.py batch6/42.mp4 cyclist.png --start 873`.

Tested with FFmpeg 7.1.6, NumPy 2.3.5, Pillow 13.0.0 and PyArrow 25.0.1.
