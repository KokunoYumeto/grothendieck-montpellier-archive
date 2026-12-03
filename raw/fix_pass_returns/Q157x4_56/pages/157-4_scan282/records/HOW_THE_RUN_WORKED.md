# How the run worked: Q157x4_56_157-4_282

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_56_157-4_282

Page: cote 157-4, scan 282. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:14:41 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=15
2026-12-03 16:16:43 UTC  CROP  P02 P02_c01.jpg scan_box=593,66,662,195 size=374x700
2026-12-03 16:16:44 UTC  CROP  P05 P05_c01.jpg scan_box=1346,159,1625,239 size=700x201
2026-12-03 16:16:44 UTC  CROP  P08 P08_c01.jpg scan_box=443,971,508,1043 size=632x700
2026-12-03 16:16:44 UTC  CROP  P09 P09_c01.jpg scan_box=864,1277,1357,1380 size=700x146
2026-12-03 16:16:44 UTC  CROP  P13 P13_c01.jpg scan_box=433,2053,520,2126 size=700x587
2026-12-03 16:16:44 UTC  CROP  P14 P14_c01.jpg scan_box=721,2010,840,2102 size=700x541
2026-12-03 16:16:45 UTC  CROP  P15 P15_c01.jpg scan_box=1341,2183,1631,2270 size=700x210
2026-12-03 16:16:45 UTC  CROP  P16 P16_c01.jpg scan_box=3,1230,594,1792 size=700x666 on=page.jpg
2026-12-03 16:16:45 UTC  CROP  P16 P16_c02.jpg scan_box=0,1533,713,2055 size=700x512 on=page.jpg
2026-12-03 16:16:45 UTC  CROP  P16 P16_c03.jpg scan_box=0,1895,634,2346 size=700x498 on=page.jpg
2026-12-03 16:19:26 UTC  READINGS  places=8 letters=8 seen_sha256=f7e146ba1246229640fb0199dfa47bde047611ebd186d6f1180b83ebe10ef207
2026-12-03 16:22:54 UTC  CROP  X01 X01_c01.jpg scan_box=301,1938,534,2081 size=700x430 on=G05
2026-12-03 16:25:06 UTC  APPLY  places=8 changed=5 page_sha256=24d4472a3fb1cd8adf97b50671576a312b0230ed38c9539ceb62d8aa613a657b answers_sha256=55790cd0a179e5f93354512b10912ce1bb727f130ac9c4556e2960feed0ab08c unknown_commands=0
2026-12-03 16:25:06 UTC  DONE  all conditions hold
```
