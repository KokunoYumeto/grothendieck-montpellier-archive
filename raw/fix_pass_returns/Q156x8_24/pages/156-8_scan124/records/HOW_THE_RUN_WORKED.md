# How the run worked: Q156x8_24_156-8_124

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_24_156-8_124

Page: cote 156-8, scan 124. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:10 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=15
2026-12-03 15:38:13 UTC  CROP  P01 P01_c01.jpg scan_box=710,49,1015,156 size=700x246
2026-12-03 15:38:13 UTC  CROP  P01 P01_c02.jpg scan_box=1068,80,1425,266 size=700x365
2026-12-03 15:38:13 UTC  CROP  P03 P03_c01.jpg scan_box=344,405,580,473 size=700x202
2026-12-03 15:38:14 UTC  CROP  P04 P04_c01.jpg scan_box=1197,359,1578,452 size=700x171
2026-12-03 15:38:14 UTC  CROP  P05 P05_c01.jpg scan_box=826,465,986,553 size=700x385
2026-12-03 15:38:14 UTC  CROP  P08 P08_c01.jpg scan_box=383,805,492,916 size=687x700
2026-12-03 15:38:15 UTC  CROP  P09 P09_c01.jpg scan_box=581,923,986,1072 size=700x258
2026-12-03 15:38:15 UTC  CROP  P10 P10_c01.jpg scan_box=559,1091,696,1159 size=700x347
2026-12-03 15:38:16 UTC  CROP  P13 P13_c01.jpg scan_box=410,1397,531,1524 size=667x700
2026-12-03 15:38:17 UTC  CROP  P14 P14_c01.jpg scan_box=637,1522,917,1666 size=700x360
2026-12-03 15:38:17 UTC  CROP  P15 P15_c01.jpg scan_box=476,1968,671,2085 size=700x420
2026-12-03 15:38:18 UTC  CROP  P15 P15_c02.jpg scan_box=669,2061,1211,2186 size=700x161
2026-12-03 15:38:18 UTC  CROP  P15 P15_c03.jpg scan_box=846,2182,1204,2344 size=700x317
2026-12-03 15:38:18 UTC  CROP  P16 P16_c01.jpg scan_box=35,857,260,1044 size=700x582 on=page.jpg
2026-12-03 15:39:44 UTC  READINGS  places=12 letters=22 seen_sha256=a309d47d2dde9203b1aea97a449ef498059df2641d9c7ee16509d3fbbe7b819f
2026-12-03 15:41:21 UTC  CROP  P15 P15_c04.jpg scan_box=922,2090,1134,2145 size=700x182
2026-12-03 15:41:21 UTC  CROP  X01 X01_c01.jpg scan_box=651,1338,778,1418 size=700x441 on=G03
2026-12-03 15:43:16 UTC  APPLY  places=12 changed=8 page_sha256=e1dc0d9ea76ce3f6c278dd2281e16372aeeb722fcdc0bc2850e9099c5d7f4e4a answers_sha256=6ef50c5f3c7bc2255566b94de319ba75a0021d65b0c1fe449d98a3499f07bffc unknown_commands=1
2026-12-03 15:43:16 UTC  DONE  all conditions hold
2026-12-03 15:43:33 UTC  APPLY  places=12 changed=8 page_sha256=487e9ccac5c8473f9e5eac635d056e4f99c8f094775f8d369644419b55954ae9 answers_sha256=65db0aece3f24ad1e290ff11912b80320251c45196e7b746033f55bceeb28188 unknown_commands=0
2026-12-03 15:43:33 UTC  DONE  all conditions hold
2026-12-03 15:44:12 UTC  DONE  all conditions hold
```
