# How the run worked: Q19_15_19_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_15_19_085

Page: cote 19, scan 85. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: P04 (none (G01 x1.00)).

## The log

```
2026-12-02 12:36:36 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=18
2026-12-02 12:38:03 UTC  CROP  P01 P01_c01.jpg scan_box=264,57,497,177 size=700x361
2026-12-02 12:38:03 UTC  CROP  P02 P02_c01.jpg scan_box=499,55,656,161 size=700x473
2026-12-02 12:38:04 UTC  CROP  P03 P03_c01.jpg scan_box=737,89,1326,155 size=700x78
2026-12-02 12:38:04 UTC  CROP  P05 P05_c01.jpg scan_box=1284,167,1450,257 size=700x380
2026-12-02 12:38:04 UTC  CROP  P07 P07_c01.jpg scan_box=496,363,909,488 size=700x212
2026-12-02 12:38:04 UTC  CROP  P07 P07_c02.jpg scan_box=842,372,1132,476 size=700x251
2026-12-02 12:38:05 UTC  CROP  P07 P07_c03.jpg scan_box=1205,375,1529,488 size=700x244
2026-12-02 12:38:05 UTC  CROP  P08 P08_c01.jpg scan_box=240,940,665,1037 size=700x160
2026-12-02 12:38:05 UTC  CROP  P09 P09_c01.jpg scan_box=954,996,1577,1148 size=700x171
2026-12-02 12:38:05 UTC  CROP  P09 P09_c02.jpg scan_box=1181,1166,1481,1295 size=700x301
2026-12-02 12:38:06 UTC  CROP  P10 P10_c01.jpg scan_box=876,1402,1113,1529 size=700x375
2026-12-02 12:38:06 UTC  CROP  P11 P11_c01.jpg scan_box=462,1575,584,1691 size=700x666
2026-12-02 12:38:06 UTC  CROP  P13 P13_c01.jpg scan_box=907,1663,1129,1760 size=700x306
2026-12-02 12:38:06 UTC  CROP  P15 P15_c01.jpg scan_box=1110,1826,1400,1948 size=700x294
2026-12-02 12:38:06 UTC  CROP  P15 P15_c02.jpg scan_box=1390,1680,1665,1928 size=700x631
2026-12-02 12:38:07 UTC  CROP  P17 P17_c01.jpg scan_box=501,1933,821,2023 size=700x197
2026-12-02 12:38:07 UTC  CROP  P18 P18_c01.jpg scan_box=700,2008,1182,2125 size=700x170
2026-12-02 12:38:07 UTC  CROP  P18 P18_c02.jpg scan_box=1160,1982,1435,2114 size=700x336
2026-12-02 12:38:07 UTC  CROP  P18 P18_c03.jpg scan_box=1502,1978,1665,2111 size=700x571
2026-12-02 12:40:28 UTC  READINGS  places=15 letters=29 seen_sha256=c1b74f94b0baab7e603b9880899ba716c33201c07cc8b160aad58ba0cf3f6105
2026-12-02 12:42:55 UTC  CROP  P09 P09_c03.jpg scan_box=1425,1000,1524,1122 size=568x700
2026-12-02 12:44:42 UTC  APPLY  places=15 changed=9 page_sha256=cf1c15fb9f7360d6aa1abea4fc229e09892850f61fd8d6232f0632b05b9e324d answers_sha256=24feb97c67e6cc7ffc24976dd72eee247512f357b38995bc36b1d45d05f18adf unknown_commands=0
2026-12-02 12:44:42 UTC  DONE  all conditions hold
2026-12-02 13:04:31 UTC  DONE  all conditions hold
```
