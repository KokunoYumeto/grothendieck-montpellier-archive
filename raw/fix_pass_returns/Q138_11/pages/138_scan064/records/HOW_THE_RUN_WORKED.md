# How the run worked: Q138_11_138_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_11_138_064

Page: cote 138, scan 64. Written by tools/done.py from out/progress.log, 2026-12-03 08:27:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:21:22 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=4
2026-12-03 08:22:32 UTC  CROP  P01 P01_c01.jpg scan_box=330,512,528,767 size=544x700
2026-12-03 08:22:33 UTC  CROP  P01 P01_c02.jpg scan_box=552,554,828,796 size=700x614
2026-12-03 08:22:33 UTC  CROP  P01 P01_c03.jpg scan_box=466,386,530,461 size=597x700
2026-12-03 08:22:34 UTC  CROP  P02 P02_c01.jpg scan_box=751,40,1083,152 size=700x236
2026-12-03 08:22:34 UTC  CROP  P02 P02_c02.jpg scan_box=754,141,1097,240 size=700x202
2026-12-03 08:22:34 UTC  CROP  P02 P02_c03.jpg scan_box=757,237,1110,339 size=700x202
2026-12-03 08:22:35 UTC  CROP  P03 P03_c01.jpg scan_box=1160,1010,1368,1089 size=700x266
2026-12-03 08:22:35 UTC  CROP  P04 P04_c01.jpg scan_box=1168,801,1277,898 size=700x623
2026-12-03 08:22:36 UTC  CROP  P05 P05_c01.jpg scan_box=19,2283,104,2351 size=700x560
2026-12-03 08:23:20 UTC  CROP  P03 P03_c02.jpg scan_box=1408,449,1529,532 size=700x480 on=G01
2026-12-03 08:23:20 UTC  CROP  P01 P01_c04.jpg scan_box=754,654,832,736 size=666x700
2026-12-03 08:24:15 UTC  READINGS  places=5 letters=9 seen_sha256=c7f854e9c77a8ae5616b0c2c678846d22ef0bd67a23cb6a42f243bde1eb49778
2026-12-03 08:27:00 UTC  APPLY  places=5 changed=4 page_sha256=74d94511967a2fc9c3ee348802a6690a64fbb2adc6fdc62aba9977f605a89490 answers_sha256=b59c8b824678905be1e7d5b181162b293c7c2ee6b6db2bf73b9d115b82483b58 unknown_commands=0
2026-12-03 08:27:00 UTC  DONE  all conditions hold
```
