# How the run worked: Q157x5a_23_157-5_642

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_23_157-5_642

Page: cote 157-5, scan 642. Written by tools/done.py from out/progress.log, 2026-12-03 18:50:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:38:03 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=19
2026-12-03 18:38:32 UTC  CROP  P01 P01_c01.jpg scan_box=1148,79,1201,140 size=608x700
2026-12-03 18:38:32 UTC  CROP  P05 P05_c01.jpg scan_box=568,634,907,714 size=700x165
2026-12-03 18:38:33 UTC  CROP  P06 P06_c01.jpg scan_box=1186,683,1336,756 size=700x341
2026-12-03 18:38:33 UTC  CROP  P08 P08_c01.jpg scan_box=641,1186,798,1260 size=700x330
2026-12-03 18:38:33 UTC  CROP  P09 P09_c01.jpg scan_box=424,1302,509,1391 size=669x700
2026-12-03 18:38:33 UTC  CROP  P15 P15_c01.jpg scan_box=310,1880,525,1995 size=700x374
2026-12-03 18:38:33 UTC  CROP  P16 P16_c01.jpg scan_box=1318,1944,1476,2027 size=700x368
2026-12-03 18:38:34 UTC  CROP  P17 P17_c01.jpg scan_box=1549,1929,1671,2011 size=700x470
2026-12-03 18:38:34 UTC  CROP  P18 P18_c01.jpg scan_box=537,2065,681,2138 size=700x355
2026-12-03 18:38:34 UTC  CROP  P19 P19_c01.jpg scan_box=397,2146,740,2247 size=700x206
2026-12-03 18:39:30 UTC  CROP  P17 P17_c02.jpg scan_box=1505,1913,1672,2014 size=700x423
2026-12-03 18:39:30 UTC  CROP  P18 P18_c02.jpg scan_box=500,2062,684,2147 size=700x323
2026-12-03 18:39:45 UTC  READINGS  places=10 letters=10 seen_sha256=716244ee37a9484c52cef3f0eb3b953edf9e3c4849396b2c6989da6a0b02ba4f
2026-12-03 18:40:05 UTC  CROP  X01 X01_c01.jpg scan_box=943,1866,1053,1925 size=700x375 on=G05
2026-12-03 18:40:05 UTC  CROP-REFUSED  P08 used=13 cap=12
2026-12-03 18:41:14 UTC  APPLY  places=10 changed=8 page_sha256=a696020d64bd8d727f9b00ab318b0e70574fa9dd1ee672ca26e8b6530d17a7d9 answers_sha256=a0bb258c34c9770fecdc766e666ec7f9a565f9ab17e838201ba81ef725a81e44 unknown_commands=0
2026-12-03 18:41:14 UTC  DONE  all conditions hold
2026-12-03 18:50:24 UTC  DONE  all conditions hold
```
