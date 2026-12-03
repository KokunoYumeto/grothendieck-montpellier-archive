# How the run worked: Q28_01_28_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q28_01_28_002

Page: cote 28, scan 2. Written by tools/done.py from out/progress.log, 2026-12-03 14:07:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:01:52 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=17
2026-12-03 14:03:03 UTC  CROP  P01 P01_c01.jpg scan_box=616,58,754,149 size=700x462
2026-12-03 14:03:03 UTC  CROP  P02 P02_c01.jpg scan_box=27,176,207,265 size=700x346
2026-12-03 14:03:03 UTC  CROP  P03 P03_c01.jpg scan_box=202,178,318,326 size=549x700
2026-12-03 14:03:03 UTC  CROP  P03 P03_c02.jpg scan_box=228,335,497,443 size=700x281
2026-12-03 14:03:03 UTC  CROP  P03 P03_c03.jpg scan_box=904,338,1325,449 size=700x185
2026-12-03 14:03:04 UTC  CROP  P06 P06_c01.jpg scan_box=1337,563,1552,658 size=700x309
2026-12-03 14:03:04 UTC  CROP  P07 P07_c01.jpg scan_box=288,673,482,760 size=700x314
2026-12-03 14:03:04 UTC  CROP  P08 P08_c01.jpg scan_box=1189,1031,1553,1135 size=700x200
2026-12-03 14:03:04 UTC  CROP  P09 P09_c01.jpg scan_box=834,1126,911,1185 size=700x536
2026-12-03 14:03:04 UTC  CROP  P10 P10_c01.jpg scan_box=366,1210,864,1293 size=700x117
2026-12-03 14:03:05 UTC  CROP  P11 P11_c01.jpg scan_box=59,1364,225,1458 size=700x396 on=G04
2026-12-03 14:03:05 UTC  CROP  P12 P12_c01.jpg scan_box=628,1289,731,1387 size=700x666
2026-12-03 14:03:05 UTC  CROP  P13 P13_c01.jpg scan_box=1327,1375,1523,1464 size=700x318
2026-12-03 14:03:05 UTC  CROP  P14 P14_c01.jpg scan_box=882,1452,1124,1557 size=700x304
2026-12-03 14:03:05 UTC  CROP  P15 P15_c01.jpg scan_box=991,1546,1376,1632 size=700x156
2026-12-03 14:03:06 UTC  CROP  P15 P15_c02.jpg scan_box=649,1633,975,1725 size=700x198
2026-12-03 14:03:06 UTC  CROP  P16 P16_c01.jpg scan_box=1036,1839,1273,1919 size=700x236
2026-12-03 14:03:06 UTC  CROP  P17 P17_c01.jpg scan_box=539,2066,695,2149 size=700x372
2026-12-03 14:03:39 UTC  CROP  P03 P03_c04.jpg scan_box=583,238,763,326 size=700x342
2026-12-03 14:05:05 UTC  READINGS  places=16 letters=32 seen_sha256=8d55fd7a974a1e58c5deeaf26c55b8be1f3e3f3875fe1bb6ac63c8c5ff55c725
2026-12-03 14:07:58 UTC  APPLY  places=16 changed=4 page_sha256=8545d1e1cfc782a5a3bc5fc9b4265f8c4abf88be6bf96378612fde27fe06c2ce answers_sha256=5daaa4ff103dfebcba20392861d41efa6150c7afe7863abbd682ae9f5ff1fb98 unknown_commands=0
2026-12-03 14:07:58 UTC  DONE  all conditions hold
```
