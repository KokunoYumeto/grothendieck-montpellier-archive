# How the run worked: P78_14_78_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_14_78_070

Page: cote 78, scan 70. Written by tools/done.py from out/progress.log, 2026-12-01 18:43:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:36:31 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=16
2026-12-01 18:38:17 UTC  CROP  P01 P01_c01.jpg scan_box=342,236,490,337 size=700x478
2026-12-01 18:38:17 UTC  CROP  P01 P01_c02.jpg scan_box=493,443,760,542 size=700x260
2026-12-01 18:38:18 UTC  CROP  P01 P01_c03.jpg scan_box=1052,472,1182,579 size=700x576
2026-12-01 18:38:19 UTC  CROP  P01 P01_c04.jpg scan_box=620,976,1096,1100 size=700x182
2026-12-01 18:38:20 UTC  CROP  P02 P02_c01.jpg scan_box=200,1179,503,1268 size=700x206
2026-12-01 18:38:20 UTC  CROP  P03 P03_c01.jpg scan_box=913,1224,1064,1296 size=700x334
2026-12-01 18:38:21 UTC  CROP  P04 P04_c01.jpg scan_box=353,1256,804,1420 size=700x255
2026-12-01 18:38:22 UTC  CROP  P05 P05_c01.jpg scan_box=523,1455,936,1574 size=700x202
2026-12-01 18:38:22 UTC  CROP  P07 P07_c01.jpg scan_box=808,1625,1120,1726 size=700x227
2026-12-01 18:38:23 UTC  CROP  P08 P08_c01.jpg scan_box=504,1704,614,1779 size=700x477
2026-12-01 18:38:23 UTC  CROP  P10 P10_c01.jpg scan_box=433,1984,598,2066 size=700x348
2026-12-01 18:38:24 UTC  CROP  P15 P15_c01.jpg scan_box=450,2267,570,2344 size=700x449
2026-12-01 18:38:24 UTC  CROP  P16 P16_c01.jpg scan_box=1217,2242,1481,2323 size=700x215
2026-12-01 18:38:24 UTC  CROP  P01 P01_c05.jpg scan_box=914,756,1013,832 size=700x537
2026-12-01 18:39:41 UTC  CROP  P06 P06_c01.jpg scan_box=228,1646,404,1737 size=700x362
2026-12-01 18:40:28 UTC  READINGS  places=13 letters=26 seen_sha256=0c18ff45b3b88dfe1def7738862dcb0f31a9afbee43e6606a782e66c4992021f
2026-12-01 18:43:44 UTC  APPLY  places=13 changed=6 page_sha256=ab8bc892248889a2821cbb54fbdeafc5739bca5c1db8e7fcfd1066b2fd8f0677 answers_sha256=5efb533b8214f1de080d35c54fcd29e6782ee8f0161879d8e0063219dea67b24 unknown_commands=0
2026-12-01 18:43:44 UTC  DONE  all conditions hold
```
