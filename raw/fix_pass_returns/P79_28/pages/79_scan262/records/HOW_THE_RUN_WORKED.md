# How the run worked: P79_28_79_262

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_28_79_262

Page: cote 79, scan 262. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:23:51 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=30
2026-12-02 08:25:36 UTC  CROP  P01 P01_c01.jpg scan_box=562,48,731,147 size=700x410
2026-12-02 08:25:36 UTC  CROP  P01 P01_c02.jpg scan_box=725,48,1079,151 size=700x204
2026-12-02 08:25:36 UTC  CROP  P02 P02_c01.jpg scan_box=552,201,1122,385 size=700x226
2026-12-02 08:25:36 UTC  CROP  P02 P02_c02.jpg scan_box=566,383,1062,550 size=700x236
2026-12-02 08:25:36 UTC  CROP  P02 P02_c03.jpg scan_box=1299,421,1622,549 size=700x277
2026-12-02 08:25:36 UTC  CROP  P03 P03_c01.jpg scan_box=372,608,617,697 size=700x254
2026-12-02 08:25:37 UTC  CROP  P05 P05_c01.jpg scan_box=666,738,1167,894 size=700x218
2026-12-02 08:25:37 UTC  CROP  P05 P05_c02.jpg scan_box=1148,747,1649,898 size=700x211
2026-12-02 08:25:37 UTC  CROP  P09 P09_c01.jpg scan_box=551,947,1069,1032 size=700x115
2026-12-02 08:25:37 UTC  CROP  P09 P09_c02.jpg scan_box=1082,906,1520,1012 size=700x169
2026-12-02 08:25:37 UTC  CROP  P13 P13_c01.jpg scan_box=605,1310,1236,1426 size=700x129
2026-12-02 08:25:37 UTC  CROP  P14 P14_c01.jpg scan_box=647,1432,1351,1552 size=700x119
2026-12-02 08:25:38 UTC  CROP  P15 P15_c01.jpg scan_box=275,1611,436,1701 size=700x391
2026-12-02 08:25:38 UTC  CROP  P17 P17_c01.jpg scan_box=294,1768,737,1862 size=700x149
2026-12-02 08:25:38 UTC  CROP  P18 P18_c01.jpg scan_box=949,1670,1566,1787 size=700x133
2026-12-02 08:25:38 UTC  CROP  P20 P20_c01.jpg scan_box=426,1953,576,2035 size=700x383
2026-12-02 08:25:38 UTC  CROP  P22 P22_c01.jpg scan_box=907,1862,1283,1967 size=700x195
2026-12-02 08:25:38 UTC  CROP  P26 P26_c01.jpg scan_box=331,2101,746,2213 size=700x189
2026-12-02 08:25:39 UTC  CROP  P27 P27_c01.jpg scan_box=946,2038,1200,2160 size=700x336
2026-12-02 08:25:39 UTC  CROP  P29 P29_c01.jpg scan_box=1160,2107,1662,2209 size=700x142
2026-12-02 08:25:39 UTC  CROP  P32 P32_c01.jpg scan_box=11,840,378,1160 size=700x610 on=page.jpg
2026-12-02 08:27:33 UTC  READINGS  places=17 letters=34 seen_sha256=4970647ac292c36faca0feebb9f462a20a263b5071b09de98901eadef14ca0d1
2026-12-02 08:29:17 UTC  CROP  P14 P14_c02.jpg scan_box=1060,1419,1364,1534 size=700x265
2026-12-02 08:32:43 UTC  APPLY  places=17 changed=11 page_sha256=7d0140560300ffe3303b45b27a7077a048dc600caf51e48a3b9e8c22f45812d4 answers_sha256=f87f92f0f43225a4743677c83bbed8e33f0f779d080feee3641d0bafe3ce17be unknown_commands=1
2026-12-02 08:32:43 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:33:39 UTC  CROP  P11 P11_c01.jpg scan_box=1116,1018,1214,1133 size=597x700 on=G03
2026-12-02 08:34:35 UTC  APPLY  places=17 changed=11 page_sha256=6a8e411b33bc755bbcf259247919f0974c39f73a7e1abf8c33d4c15e71946d62 answers_sha256=2a71bb777be8d4574ecb0f16b8b1101c735d931404fd9381428e9e63a4023c88 unknown_commands=0
2026-12-02 08:34:35 UTC  DONE  all conditions hold
2026-12-02 08:37:00 UTC  DONE  all conditions hold
```
