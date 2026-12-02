# How the run worked: Q23_08_23_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_08_23_062

Page: cote 23, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 11:52:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:30:13 UTC  PLACES  places=18 pictures=8 his=0 placed_by_map=42
2026-12-02 11:30:53 UTC  CROP  P01 P01_c01.jpg scan_box=325,54,527,115 size=700x211
2026-12-02 11:30:53 UTC  CROP  P03 P03_c01.jpg scan_box=1230,62,1543,113 size=700x114
2026-12-02 11:30:53 UTC  CROP  P04 P04_c01.jpg scan_box=530,99,706,164 size=700x259
2026-12-02 11:30:54 UTC  CROP  P05 P05_c01.jpg scan_box=1132,150,1380,225 size=700x212
2026-12-02 11:30:54 UTC  CROP  P12 P12_c01.jpg scan_box=1259,439,1324,486 size=700x506
2026-12-02 11:30:54 UTC  CROP  P13 P13_c01.jpg scan_box=1054,555,1227,610 size=700x223
2026-12-02 11:30:54 UTC  CROP  P15 P15_c01.jpg scan_box=807,741,937,792 size=700x275
2026-12-02 11:30:54 UTC  CROP  P17 P17_c01.jpg scan_box=1357,990,1469,1046 size=700x350
2026-12-02 11:30:55 UTC  CROP  P24 P24_c01.jpg scan_box=1352,1109,1419,1167 size=700x606
2026-12-02 11:30:55 UTC  CROP  P26 P26_c01.jpg scan_box=1364,1166,1494,1236 size=700x377
2026-12-02 11:30:55 UTC  CROP  P27 P27_c01.jpg scan_box=316,1212,679,1264 size=700x100
2026-12-02 11:30:55 UTC  CROP  P30 P30_c01.jpg scan_box=584,1368,939,1432 size=700x126
2026-12-02 11:30:55 UTC  CROP  P31 P31_c01.jpg scan_box=847,1421,1121,1488 size=700x171
2026-12-02 11:30:55 UTC  CROP  P32 P32_c01.jpg scan_box=858,1539,1019,1620 size=700x352
2026-12-02 11:30:56 UTC  CROP  P36 P36_c01.jpg scan_box=1169,1606,1255,1660 size=700x440
2026-12-02 11:30:56 UTC  CROP  P38 P38_c01.jpg scan_box=1358,1796,1468,1856 size=700x382
2026-12-02 11:30:56 UTC  CROP  P40 P40_c01.jpg scan_box=920,1893,1063,1992 size=700x485
2026-12-02 11:30:56 UTC  CROP  P43 P43_c01.jpg scan_box=43,1479,310,1682 size=700x532 on=G06
2026-12-02 11:31:38 UTC  READINGS  places=18 letters=33 seen_sha256=10ac2afe971308770ac742dcbe0558525c0aaf93a779c66ec63dd88e03c07303
2026-12-02 11:32:42 UTC  CROP  P43 P43_c02.jpg scan_box=138,1482,288,1533 size=700x238 on=G06
2026-12-02 11:32:42 UTC  CROP  P31 P31_c02.jpg scan_box=1061,1424,1119,1483 size=688x700
2026-12-02 11:32:42 UTC  CROP  P43 P43_c03.jpg scan_box=83,1613,199,1681 size=700x410 on=G06
2026-12-02 11:34:10 UTC  APPLY  places=18 changed=7 page_sha256=e9839388c679e426d0d7e5116672725cb61acaaa90c46bb781cd5629415a1d0f answers_sha256=da24d22e0ae205a9b611c965aac4c460ed5df4ee3caa89905e011c296d4d95b5 unknown_commands=0
2026-12-02 11:34:10 UTC  DONE  all conditions hold
2026-12-02 11:52:34 UTC  DONE  all conditions hold
```
