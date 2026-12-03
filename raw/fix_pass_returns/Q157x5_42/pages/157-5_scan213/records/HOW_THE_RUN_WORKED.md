# How the run worked: Q157x5_42_157-5_213

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_42_157-5_213

Page: cote 157-5, scan 213. Written by tools/done.py from out/progress.log, 2026-12-03 18:26:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:21:40 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=13
2026-12-03 18:22:20 UTC  CROP  P03 P03_c01.jpg scan_box=994,279,1491,368 size=700x125
2026-12-03 18:22:20 UTC  CROP  P08 P08_c01.jpg scan_box=961,1068,1308,1239 size=700x345
2026-12-03 18:22:21 UTC  CROP  P08 P08_c02.jpg scan_box=1373,1049,1680,1145 size=700x219
2026-12-03 18:22:21 UTC  CROP  P08 P08_c03.jpg scan_box=885,1245,1206,1357 size=700x244
2026-12-03 18:22:21 UTC  CROP  P09 P09_c01.jpg scan_box=428,1708,752,1814 size=700x229
2026-12-03 18:22:21 UTC  CROP  P13 P13_c01.jpg scan_box=495,2170,1055,2299 size=700x161
2026-12-03 18:23:29 UTC  READINGS  places=4 letters=4 seen_sha256=c8e74e6fb79b89670bf5baca31540b3416a6bf869813d33b34f0aa4a42b053aa
2026-12-03 18:25:06 UTC  CROP  X01 X01_c01.jpg scan_box=944,514,1111,599 size=700x356 on=G01
2026-12-03 18:26:01 UTC  APPLY  places=4 changed=4 page_sha256=e6bb5c0aeea5fcc5b7271bfd7fd74eff62bbf6413300e531ac62537459479bf8 answers_sha256=c190ab114444065d193d5e87580779df66f70450ac7600eac7426cca493bc68b unknown_commands=0
2026-12-03 18:26:01 UTC  DONE  all conditions hold
```
